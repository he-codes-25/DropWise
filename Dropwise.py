import flet as ft
import flet_map as ftm
import requests
import os
from dotenv import load_dotenv
load_dotenv()
polyselect=False
key=os.getenv("GEOAPIFY_KEY")
def coords(place):
    res=requests.get('https://api.geoapify.com/v1/geocode/search',params={'text':place,'apiKey':key}).json()
    return res['features'][0]['geometry']['coordinates']
def main(page:ft.Page):
    page.padding=0
    pins=ftm.MarkerLayer(markers=[])
    points=[]

    loccard=ft.Container(padding=20, bgcolor="#FFFFFF", border_radius=15, border=ft.Border.all(1, "#D5E2F5"),
                           shadow=ft.BoxShadow(blur_radius=12, color="#C5D5EB", offset=ft.Offset(0, 3)))
    elecard=ft.Container(padding=20, bgcolor="#FFFFFF", border_radius=15, border=ft.Border.all(1, "#D5E2F5"),
                           shadow=ft.BoxShadow(blur_radius=12, color="#C5D5EB", offset=ft.Offset(0, 3)))
    areacard = ft.Container(padding=20, bgcolor="#FFFFFF", border_radius=15, border=ft.Border.all(1, "#D5E2F5"),
                           shadow=ft.BoxShadow(blur_radius=12, color="#C5D5EB", offset=ft.Offset(0, 3)))
    capacard = ft.Container(padding=20, bgcolor="#FFFFFF", border_radius=15, border=ft.Border.all(1, "#D5E2F5"),
                            shadow=ft.BoxShadow(blur_radius=12, color="#C5D5EB", offset=ft.Offset(0, 3)))
    chartcard = ft.Container(padding=15,bgcolor="#FFFFFF",border_radius=15,border=ft.Border.all(1,"#D5E2F5"),shadow=ft.BoxShadow(blur_radius=12,color="#C5D5EB",offset=ft.Offset(0,3)),content=ft.Text("Monthly Rainfall",size=18,weight=ft.FontWeight.BOLD))
    layer=ftm.PolygonLayer(polygons=[])
    def on_tap(e):
        if e.name=='tap' and polyselect==True:
            points.append(e.coordinates)
            layer.polygons=[ftm.PolygonMarker(coordinates=points,color=ft.Colors.with_opacity(0.3,ft.Colors.BLUE),border_color=ft.Colors.LIGHT_BLUE,border_stroke_width=3)]
            page.update()
    m=ftm.Map(expand=True, initial_zoom=18,interaction_configuration=ftm.InteractionConfiguration(flags=ftm.InteractionFlag.ALL),min_zoom=2,on_tap=on_tap,max_zoom=22, layers=[ftm.TileLayer(url_template="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",max_native_zoom=18),ftm.TileLayer(url_template="https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}",max_native_zoom=20),pins,layer])
    async def search(place):
        place=place.control.value
        lon,lat=coords(place)
        pos=ftm.MapLatitudeLongitude(lat,lon)
        pins.markers=[ftm.Marker(coordinates=pos,content=ft.Icon(ft.Icons.LOCATION_ON,color=ft.Colors.RED))]
        pins.update()
        await m.move_to(destination=ftm.MapLatitudeLongitude(lat,lon),zoom=19)

    async def zoomin(e):
        await m.zoom_in()
    async def zoomout(e):
        await m.zoom_out()
    def bpolygons(e):
        global polyselect
        if polyselect==False:
            polyselect=True
            sidebutton.bgcolor = ft.Colors.LIGHT_BLUE_100
        else:
            polyselect=False
            sidebutton.bgcolor=ft.Colors.WHITE
    def undo(e):
        if len(points)>3:
            points.pop()
            layer.polygons = [ftm.PolygonMarker(coordinates=points, color=ft.Colors.with_opacity(0.3, ft.Colors.BLUE),
                                                border_color=ft.Colors.LIGHT_BLUE, border_stroke_width=3)]
            page.update()
        else:
            points.clear()
    def clear(e):
        points.clear()
    def results(e):
        if len(points)>3:
            close.visible=True
            params={'latitude':points[0].latitude,'longitude':points[0].longitude,'start_date': '2025-01-01','end_date': '2025-12-31','daily':'rain_sum,precipitation_sum','precipitation_unit':'mm'}
            data=requests.get('https://archive-api.open-meteo.com/v1/archive',params=params).json()
            loccard.content=ft.Row([ft.Icon(ft.Icons.LOCATION_ON, color="#2196F3"), ft.Column(
                [ft.Text(f"Lat:{points[0].latitude}", size=16), ft.Text(f"Lon:{points[1].longitude}", size=16)], spacing=2)])
            elecard.content=ft.Row([ft.Icon(ft.Icons.TERRAIN, color="#2196F3"), ft.Column(
                [ft.Text(f"Elevation:", weight=ft.FontWeight.BOLD, size=16),
                 ft.Text(f"{data['elevation']} m", size=18)], spacing=2)])
            area = abs(sum(points[i].longitude * points[(i+1)%len(points)].latitude - points[(i+1)%len(points)].longitude*points[i].latitude for i in range(len(points))) * 111320 ** 2 * 0.5 * 0.75)
            areacard.content = ft.Row([ft.Icon(ft.Icons.TERRAIN, color="#2196F3"), ft.Column(
                [ft.Text(f"Terrace Area:", weight=ft.FontWeight.BOLD, size=16),
                 ft.Text(f"{area:.5f} m²", size=18)], spacing=2)])
            months = [0] * 12
            for i in range(len(data['daily']['time'])):
                m = int(data['daily']['time'][i][5:7]) - 1
                months[m] += data['daily']['rain_sum'][i]

            names=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
            highest = max(months) or 1
            # noinspection bad-argument-type
            chartcard.content = ft.Column([ft.Text("Monthly Rainfall", size=20, weight="bold")] + [ft.Row(
                [ft.Text(names[i], width=35),
                 ft.Container(width=months[i] / highest * 130, height=18, bgcolor="#2196F3", border_radius=5),
                 ft.Text(f"{months[i]:.0f} mm")]) for i in range(12)], scroll=ft.ScrollMode.AUTO)
            chartcard.width=700
            tsize=max(months)*area*0.8
            cost=2.5*tsize
            capacard.content = ft.Row([ft.Icon(ft.Icons.WATER_DROP, color="#2196F3"), ft.Column(
                [ft.Text(f"Recommended Tank Size",weight=ft.FontWeight.BOLD,size=18),ft.Text(f"{tsize:,.0f} Litres",size=16),ft.Text(f"Estimated Cost: ₹{cost/100000:.2f} Lakhs",size=16)],
                spacing=2)])
            rpage.visible=True
            page.update()
    def closing(e):
        rpage.visible=False
    zoombox=ft.Container(top=470, left=1190,bgcolor='white',border_radius=12,padding=4,shadow=ft.BoxShadow(blur_radius=12,color=ft.Colors.with_opacity(0.65, ft.Colors.BLACK),offset=(0,6)),content=ft.Column(tight=True, spacing=2, controls=[ft.IconButton(icon=ft.Icons.ADD, on_click=zoomin),ft.IconButton(icon=ft.Icons.REMOVE, on_click=zoomout)]))
    sidebutton=ft.Container(top=130, left=24, bgcolor='white', border_radius=12, padding=4,shadow=ft.BoxShadow(blur_radius=12, color=ft.Colors.with_opacity(0.65, ft.Colors.BLACK),offset=(0,6)),content=ft.Column(tight=True, spacing=2, controls=[ft.IconButton(icon=ft.Icons.PENTAGON_OUTLINED, icon_size=26,icon_color='#2563EB',bgcolor=ft.Colors.WHITE,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=9), padding=0), on_click=bpolygons),ft.IconButton(icon=ft.Icons.UNDO_ROUNDED, icon_size=26,icon_color=ft.Colors.BLACK, bgcolor=ft.Colors.WHITE,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=9), padding=0), on_click=undo),ft.IconButton(icon=ft.Icons.DELETE_OUTLINE_ROUNDED, icon_size=26, bgcolor=ft.Colors.WHITE,icon_color=ft.Colors.RED_600,style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=9), padding=0), on_click=clear)]))
    result=ft.Container(top=270,left=24,bgcolor='white',border_radius=12,padding=4,shadow=ft.BoxShadow(blur_radius=12,color=ft.Colors.with_opacity(0.65,ft.Colors.BLACK)),offset=(0,6),content=ft.Column(tight=True, spacing=2, controls=[ft.TextButton(content='Results',icon=ft.Icons.ASSESSMENT_OUTLINED,on_click=results,style=ft.ButtonStyle(icon_size=36,color=ft.Colors.BLACK,bgcolor=ft.Colors.WHITE,shape=ft.RoundedRectangleBorder(radius=9)))]))
    rpage=ft.Container(top=100,content=ft.Column([ft.Text("RainWater Harvesting Report",size=26,weight=ft.FontWeight.BOLD,color="#17365D"),ft.Row([loccard,elecard,areacard,capacard],wrap=True),chartcard],spacing=20,scroll=ft.ScrollMode.AUTO),padding=20,bgcolor="#FFFFFF",border_radius=15,shadow=ft.BoxShadow(blur_radius=12,color="#C5D5EB",offset=ft.Offset(0, 3)),width=800,height=400)
    rpage.visible=False
    close=ft.Container(top=120,right=280,content=ft.IconButton(icon=ft.Icons.CLOSE,icon_color="#17365D",on_click=closing))
    close.visible=False
    points.clear()
    page.add(ft.Stack(
        expand=True,
        alignment=ft.Alignment.TOP_CENTER,
        controls=[
            m,
            ft.Container(
                top=30,
                shadow=ft.BoxShadow(blur_radius=12, color=ft.Colors.with_opacity(0.65, ft.Colors.BLACK),offset=(0,6)),
                content=ft.SearchBar(bar_hint_text='Search Your Location...',on_submit=search,bar_leading=ft.Icon(ft.Icons.SEARCH,color=ft.Colors.BLACK)),
                width=500,
                height=50,
                border_radius=20
            ),
            zoombox,
            sidebutton,
            result,
            rpage,
            close
        ]

    ))
ft.run(main,view=ft.AppView.WEB_BROWSER)