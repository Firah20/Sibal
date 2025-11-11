from dash import html, dcc

def create_sidebar():
    return html.Div([
        html.H2("MENU SIBAL", style={
            'color': 'white', 
            'textAlign': 'center',
            'padding': '20px 0',
            'borderBottom': '1px solid #444'
        }),
        
        html.Div([
            # Akuntansi Dasar
            html.H4("Akuntansi Dasar", style={'color': '#FFD700', 'padding': '10px 20px', 'margin': '0'}),
            
            dcc.Link('📒 Jurnal Umum', href='/jurnal-umum', style=sidebar_link_style()),
            dcc.Link('📋 Jurnal Khusus', href='/jurnal-khusus', style=sidebar_link_style()),
            dcc.Link('📚 Buku Besar', href='/buku-besar', style=sidebar_link_style()),
            dcc.Link('📑 Buku Besar Pembantu', href='/buku-besar-pembantu', style=sidebar_link_style()),
            dcc.Link('⚖️ Neraca Saldo', href='/neraca-saldo', style=sidebar_link_style()),
            
            # Penyesuaian & Laporan
            html.H4("Penyesuaian & Laporan", style={'color': '#FFD700', 'padding': '10px 20px', 'margin': '20px 0 0 0'}),
            
            dcc.Link('🔄 Jurnal Penyesuaian', href='/jurnal-penyesuaian', style=sidebar_link_style()),
            dcc.Link('📊 Neraca Setelah Penyesuaian', href='/neraca-setelah-penyesuaian', style=sidebar_link_style()),
            dcc.Link('📈 Laporan Laba Rugi', href='/laporan-laba-rugi', style=sidebar_link_style()),
            dcc.Link('🏦 Laporan Keuangan', href='/laporan-keuangan', style=sidebar_link_style()),
            
        ], style={'padding': '10px 0'})
        
    ], style={
        'position': 'fixed',
        'left': 0,
        'top': 0,
        'width': '280px',
        'height': '100vh',
        'backgroundColor': '#2C3E50',
        'overflowY': 'auto'
    })

def sidebar_link_style():
    return {
        'display': 'block',
        'color': 'white',
        'padding': '12px 20px',
        'textDecoration': 'none',
        'borderBottom': '1px solid #34495E',
        'fontSize': '16px',
        'transition': 'background-color 0.3s'
    }