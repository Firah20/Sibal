from dash import Dash, html, dcc, callback, Input, Output

# ================================
# 1. INITIALIZE APP (PALING ATAS)
# ================================
app = Dash(__name__, suppress_callback_exceptions=True)

# ================================
# 2. HELPER FUNCTIONS 
# ================================
def sidebar_link_style(active=False):
    base_style = {
        'display': 'block',
        'color': 'white',
        'padding': '12px 20px',
        'textDecoration': 'none',
        'borderBottom': '1px solid #34495E',
        'fontSize': '15px',
        'transition': 'all 0.3s ease'
    }
    
    if active:
        base_style.update({
            'backgroundColor': '#34495E',
            'borderLeft': '4px solid #FFD700',
            'fontWeight': 'bold'
        })
    
    return base_style

def create_simple_page(title, description):
    return html.Div([
        html.Div([
            html.H2(title, style={
                'color': '#2C3E50',
                'marginBottom': '15px',
                'borderBottom': '2px solid #2E86AB',
                'paddingBottom': '10px'
            }),
            html.P(description, style={
                'color': '#7F8C8D',
                'marginBottom': '25px',
                'fontSize': '16px'
            }),
            html.Div([
                html.H4("🛠️ Fitur dalam Pengembangan", style={'color': '#E74C3C', 'textAlign': 'center'}),
                html.P("Fitur ini akan segera tersedia. Silakan gunakan menu lain di sidebar.", 
                      style={'textAlign': 'center', 'color': '#7F8C8D'})
            ], style={
                'padding': '40px',
                'backgroundColor': '#FDF2E9',
                'borderRadius': '8px',
                'border': '1px dashed #E74C3C',
                'textAlign': 'center'
            })
        ], style={'padding': '30px', 'backgroundColor': 'white', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
    ])

def feature_card(title, description):
    return html.Div([
        html.H4(title, style={
            'color': '#2C3E50',
            'marginBottom': '10px',
            'fontSize': '16px'
        }),
        html.P(description, style={
            'color': '#7F8C8D',
            'fontSize': '14px',
            'lineHeight': '1.4'
        })
    ], style={
        'padding': '20px',
        'backgroundColor': 'white',
        'borderRadius': '8px',
        'boxShadow': '0 2px 4px rgba(0,0,0,0.05)',
        'marginBottom': '15px',
        'borderLeft': '3px solid #2E86AB'
    })

def stat_card(title, value, color):
    return html.Div([
        html.H4(title, style={
            'color': '#7F8C8D',
            'fontSize': '14px',
            'marginBottom': '8px'
        }),
        html.H3(value, style={
            'color': color,
            'fontSize': '24px',
            'fontWeight': 'bold',
            'margin': '0'
        })
    ], style={
        'textAlign': 'center',
        'padding': '20px',
        'backgroundColor': 'white',
        'borderRadius': '8px',
        'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
        'minWidth': '150px'
    })

# ================================
# 3. SIDEBAR COMPONENT
# ================================
def create_sidebar():
    return html.Div([
        html.H2("MENU SIBAL", style={
            'color': 'white', 
            'textAlign': 'center',
            'padding': '20px 0',
            'borderBottom': '1px solid #444',
            'fontSize': '24px',
            'fontWeight': 'bold'
        }),
        
        html.Div([
            # Menu Utama
            html.H4("🏠 NAVIGASI UTAMA", style={
                'color': '#FFD700', 
                'padding': '15px 20px 5px 20px', 
                'margin': '0',
                'fontSize': '16px',
                'borderBottom': '1px solid #34495E'
            }),
            
            dcc.Link('📊 Dashboard Utama', href='/', style=sidebar_link_style(active=True)),
            
            # Akuntansi Dasar
            html.H4("📊 AKUNTANSI DASAR", style={
                'color': '#FFD700', 
                'padding': '15px 20px 5px 20px', 
                'margin': '20px 0 0 0',
                'fontSize': '16px',
                'borderBottom': '1px solid #34495E'
            }),
            
            dcc.Link('📒 Jurnal Umum', href='/jurnal-umum', style=sidebar_link_style()),
            dcc.Link('📋 Jurnal Khusus', href='/jurnal-khusus', style=sidebar_link_style()),
            dcc.Link('📚 Buku Besar', href='/buku-besar', style=sidebar_link_style()),
            dcc.Link('📑 Buku Besar Pembantu', href='/buku-besar-pembantu', style=sidebar_link_style()),
            dcc.Link('⚖️ Neraca Saldo', href='/neraca-saldo', style=sidebar_link_style()),
            
            # Penyesuaian & Laporan
            html.H4("📈 LAPORAN & ANALISIS", style={
                'color': '#FFD700', 
                'padding': '15px 20px 5px 20px', 
                'margin': '20px 0 0 0',
                'fontSize': '16px',
                'borderBottom': '1px solid #34495E'
            }),
            
            dcc.Link('🔄 Jurnal Penyesuaian', href='/jurnal-penyesuaian', style=sidebar_link_style()),
            dcc.Link('📊 Neraca Setelah Penyesuaian', href='/neraca-setelah-penyesuaian', style=sidebar_link_style()),
            dcc.Link('💹 Laporan Laba Rugi', href='/laporan-laba-rugi', style=sidebar_link_style()),
            dcc.Link('🏦 Laporan Keuangan', href='/laporan-keuangan', style=sidebar_link_style()),
            
        ], style={'padding': '10px 0'})
        
    ], style={
        'position': 'fixed',
        'left': 0,
        'top': 0,
        'width': '280px',
        'height': '100vh',
        'backgroundColor': '#2C3E50',
        'overflowY': 'auto',
        'boxShadow': '2px 0 5px rgba(0,0,0,0.1)'
    })

# ================================
# 4. DASHBOARD LAYOUT
# ================================
def dashboard_layout():
    return html.Div([
        # Header Section
        html.Div([
            html.H1("SIBAL", style={
                'textAlign': 'center', 
                'color': '#2C3E50', 
                'fontSize': '48px',
                'fontWeight': 'bold',
                'marginBottom': '10px',
                'textShadow': '2px 2px 4px rgba(0,0,0,0.1)'
            }),
            html.H2("Sistem Informasi Berbasis Akuntansi Ikan Bawal", style={
                'textAlign': 'center', 
                'color': '#7F8C8D', 
                'fontSize': '18px',
                'fontWeight': 'normal',
                'marginBottom': '40px',
                'fontStyle': 'italic'
            })
        ], style={
            'padding': '40px 20px',
            'backgroundColor': 'white',
            'borderRadius': '10px',
            'boxShadow': '0 4px 6px rgba(0,0,0,0.1)',
            'marginBottom': '30px'
        }),
        
        # Welcome Section
        html.Div([
            html.H3("🎯 Selamat Datang di SIBAL", style={
                'color': '#2C3E50',
                'marginBottom': '20px'
            }),
            html.P("""
                SIBAL (Sistem Informasi Berbasis Akuntansi Ikan Bawal) adalah platform komprehensif 
                yang dirancang khusus untuk membantu usaha budidaya dan perdagangan ikan bawal dalam 
                mengelola pencatatan akuntansi secara digital dan terintegrasi.
            """, style={
                'fontSize': '16px',
                'lineHeight': '1.6',
                'color': '#5D6D7E',
                'textAlign': 'justify',
                'marginBottom': '25px'
            })
        ], style={
            'padding': '30px',
            'backgroundColor': '#F8F9FA',
            'borderRadius': '8px',
            'marginBottom': '30px',
            'borderLeft': '5px solid #2E86AB'
        }),
        
        # Features Grid
        html.Div([
            html.H3("🚀 Fitur Utama SIBAL", style={
                'color': '#2C3E50',
                'marginBottom': '25px',
                'textAlign': 'center'
            }),
            
            html.Div([
                # Column 1
                html.Div([
                    feature_card("📒 Jurnal Umum", "Pencatatan transaksi harian secara sistematis dan terstruktur"),
                    feature_card("📚 Buku Besar", "Ringkasan semua transaksi per akun untuk analisis keuangan"),
                    feature_card("⚖️ Neraca Saldo", "Pengecekan keseimbangan antara debit dan kredit")
                ], style={'flex': '1', 'padding': '10px'}),
                
                # Column 2
                html.Div([
                    feature_card("📊 Laporan Laba Rugi", "Analisis profitabilitas usaha ikan bawal Anda"),
                    feature_card("🏦 Laporan Keuangan", "Laporan lengkap posisi keuangan bisnis"),
                    feature_card("🔍 Buku Besar Pembantu", "Detail transaksi untuk akun-akun tertentu")
                ], style={'flex': '1', 'padding': '10px'}),
            ], style={'display': 'flex', 'gap': '20px'})
            
        ], style={
            'padding': '30px',
            'backgroundColor': 'white',
            'borderRadius': '10px',
            'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'
        })
        
    ])

# ================================
# 5. MAIN APP LAYOUT
# ================================
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    
    # Sidebar
    create_sidebar(),
    
    # Main Content Area
    html.Div(id='page-content', style={
        'marginLeft': '280px',
        'padding': '30px',
        'minHeight': '100vh',
        'backgroundColor': '#f8f9fa',
        'fontFamily': 'Arial, sans-serif'
    })
])

# ================================
# 6. ROUTING CALLBACK (PENTING!)
# ================================
@callback(
    Output('page-content', 'children'),
    Input('url', 'pathname')
)
def display_page(pathname):
    if pathname == '/jurnal-umum':
        return html.Div([
            html.Div([
                html.H2("📒 Jurnal Umum", style={
                    'color': '#2C3E50',
                    'marginBottom': '20px'
                }),
                html.P("Fitur untuk mencatat semua transaksi keuangan harian", style={
                    'color': '#7F8C8D',
                    'marginBottom': '30px'
                }),
                html.P("🛠️ Fitur dalam pengembangan...")
            ], style={'padding': '30px', 'backgroundColor': 'white', 'borderRadius': '10px'})
        ])
    
    elif pathname == '/jurnal-khusus':
        return create_simple_page("📋 Jurnal Khusus", "Fitur untuk jurnal khusus (penjualan, pembelian, penerimaan kas, pengeluaran kas)")
    
    elif pathname == '/buku-besar':
        return create_simple_page("📚 Buku Besar", "Ringkasan semua transaksi per akun")
    
    elif pathname == '/buku-besar-pembantu':
        return create_simple_page("📑 Buku Besar Pembantu", "Detail transaksi untuk akun-akun tertentu")
    
    elif pathname == '/neraca-saldo':
        return create_simple_page("⚖️ Neraca Saldo", "Pengecekan keseimbangan antara debit dan kredit")
    
    elif pathname == '/jurnal-penyesuaian':
        return create_simple_page("🔄 Jurnal Penyesuaian", "Penyesuaian transaksi di akhir periode akuntansi")
    
    elif pathname == '/neraca-setelah-penyesuaian':
        return create_simple_page("📊 Neraca Setelah Penyesuaian", "Neraca saldo setelah dilakukan penyesuaian")
    
    elif pathname == '/laporan-laba-rugi':
        return create_simple_page("💹 Laporan Laba Rugi", "Analisis profitabilitas usaha ikan bawal")
    
    elif pathname == '/laporan-keuangan':
        return create_simple_page("🏦 Laporan Keuangan", "Laporan lengkap posisi keuangan bisnis")
    
    else:
        # Dashboard/Home Page (default ketika pertama kali buka)
        return dashboard_layout()

# ================================
# 7. RUN APP (PALING BAWAH)
# ================================
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8050)