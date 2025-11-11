from dash import html

def jurnal_umum_layout():
    return html.Div([
        html.H2("📒 Jurnal Umum"),
        html.P("Halaman untuk mencatat transaksi jurnal umum"),
        html.Div([
            html.H3("Form Input Jurnal Umum"),
            # Form akan ditambahkan nanti
        ], style={'border': '1px solid #ddd', 'padding': '20px', 'marginTop': '20px'})
    ])