"""Tests for the COVID-19 extraction scripts under ``Proyecto/scripts``.

These scripts were originally used to turn accessibility-tree JSON exports from
the INS dashboard into tidy CSV files. The extraction functions are pure (they
only read JSON); pandas is imported at module level solely to write the CSV in
the ``__main__`` block. The tests therefore run with the standard library alone
by stubbing pandas when it is not installed.

Run from the repository root with:

    python3 -m unittest discover -s Proyecto/scripts/tests
"""

import json
import os
import sys
import tempfile
import types
import unittest

SCRIPTS_DIR = os.path.dirname( os.path.dirname( os.path.abspath( __file__ ) ) )
sys.path.insert( 0, SCRIPTS_DIR )

# pandas is only used for CSV output in the scripts' entry points; provide a
# stub so importing the modules under test needs no third-party packages.
if "pandas" not in sys.modules:
    try:
        import pandas  # noqa: F401
    except ModuleNotFoundError:
        sys.modules[ "pandas" ] = types.ModuleType( "pandas" )
    # end try
# end if

from procesar_fallecidos_covid import extraer_fallecidos  # noqa: E402
from procesar_positivos_departamento import extraer_positivos_departamento  # noqa: E402
from procesar_tasas_departamento import extraer_filas, limpiar_tasa  # noqa: E402


def _write_json( data ):
    fd, path = tempfile.mkstemp( suffix = ".json" )
    with os.fdopen( fd, "w", encoding = "utf-8" ) as f:
        json.dump( data, f, ensure_ascii = False )
    # end with
    return path
# end def


class FallecidosExtractionTests( unittest.TestCase ):

    def test_matches_expected_pattern( self ):
        payload = {
            "name": "root",
            "role": "root",
            "children": [
                {
                    "name": "12 Fallecidos: 3: 24/03/2020",
                    "role": "image",
                    "children": [],
                }
            ],
        }
        path = _write_json( payload )
        try:
            self.assertEqual(
                extraer_fallecidos( path ),
                [ { "fecha": "24/03/2020", "cant_fallecidos": 3 } ],
            )
        finally:
            os.remove( path )
        # end try
    # end def

    def test_real_export_is_non_empty_and_well_formed( self ):
        path = os.path.join( SCRIPTS_DIR, "muertos_covid_fecha_raw.json" )
        if not os.path.exists( path ):
            self.skipTest( "raw export not present" )
        # end if
        records = extraer_fallecidos( path )
        self.assertGreater( len( records ), 0 )
        for record in records:
            self.assertEqual( set( record ), { "fecha", "cant_fallecidos" } )
            self.assertIsInstance( record[ "cant_fallecidos" ], int )
            parts = record[ "fecha" ].split( "/" )
            self.assertEqual( len( parts ), 3 )
        # end for
    # end def
# end class


class PositivosExtractionTests( unittest.TestCase ):

    def test_matches_expected_pattern( self ):
        payload = {
            "name": "root",
            "role": "root",
            "children": [
                {
                    "name": "Antioquia. Casos positivos de hoy: 10. 500 Casos totales",
                    "role": "button",
                    "children": [],
                }
            ],
        }
        path = _write_json( payload )
        try:
            self.assertEqual(
                extraer_positivos_departamento( path ),
                [ {
                    "departamento": "Antioquia",
                    "positivos_hoy": 10,
                    "positivos_totales": 500,
                } ],
            )
        finally:
            os.remove( path )
        # end try
    # end def

    def test_real_export_is_non_empty_and_well_formed( self ):
        path = os.path.join( SCRIPTS_DIR, "positivos_covid_departamento_raw.json" )
        if not os.path.exists( path ):
            self.skipTest( "raw export not present" )
        # end if
        records = extraer_positivos_departamento( path )
        self.assertGreater( len( records ), 0 )
        for record in records:
            self.assertEqual(
                set( record ),
                { "departamento", "positivos_hoy", "positivos_totales" },
            )
            self.assertIsInstance( record[ "positivos_hoy" ], int )
            self.assertIsInstance( record[ "positivos_totales" ], int )
        # end for
    # end def
# end class


class TasasExtractionTests( unittest.TestCase ):

    def test_matches_expected_rows( self ):
        payload = {
            "children": [
                {
                    "role": "row",
                    "children": [
                        { "children": [ { "name": "11" } ] },
                        { "children": [ { "name": "22,783.70" } ] },
                        { "children": [ { "name": "BOGOTA" } ] },
                    ],
                }
            ]
        }
        path = _write_json( payload )
        try:
            self.assertEqual(
                extraer_filas( path ),
                [ {
                    "codigo_dane": "11",
                    "tasa": "22,783.70",
                    "departamento": "BOGOTA",
                } ],
            )
        finally:
            os.remove( path )
        # end try
    # end def

    def test_real_export_is_non_empty( self ):
        path = os.path.join( SCRIPTS_DIR, "tasa_incidencia_departamento.json" )
        if not os.path.exists( path ):
            self.skipTest( "raw export not present" )
        # end if
        rows = extraer_filas( path )
        self.assertGreater( len( rows ), 0 )
        for row in rows:
            self.assertEqual( set( row ), { "codigo_dane", "tasa", "departamento" } )
        # end for
    # end def

    def test_limpiar_tasa_removes_thousands_separator( self ):
        self.assertAlmostEqual( limpiar_tasa( "22,783.70" ), 22783.70 )
        self.assertAlmostEqual( limpiar_tasa( "1,234.5" ), 1234.5 )
    # end def

    def test_limpiar_tasa_returns_none_on_invalid( self ):
        self.assertIsNone( limpiar_tasa( "no-data" ) )
    # end def
# end class


if __name__ == "__main__":
    unittest.main( )
# end if
