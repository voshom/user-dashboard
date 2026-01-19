import dash
from dash import html, dcc, dcc
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc

from user_dashboard.dependencies import *
from user_dashboard.layouts import *
from user_dashboard.components import *

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div([
    dbc.Container(
        [
            dbc.Row(
                [
                    dbc.Col(
                        html.H1(
                            id="title",
                            children="User Dashboard"
                        ),
                        md=12
                    ),
                ],
                align="center",
                justify="center"
            ),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            Navbar()
                        ],
                        md=12
                    ),
                ],
                align="center",
                justify="center"
            ),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            MainContent()
                        ],
                        md=12
                    ),
                ],
                align="center",
                justify="center"
            )
        ],
        fluid=True,
        className="p-5"
    )
])

if __name__ == '__main__':
    app.run_server(debug=True)