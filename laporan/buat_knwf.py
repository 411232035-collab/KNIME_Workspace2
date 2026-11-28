"""Membuat 5 file workflow KNIME (.knwf) yang bisa di-import ke KNIME Desktop."""
import os, zipfile, uuid
from xml.sax.saxutils import escape

ROOT = r"C:\Users\41123\Documents\KNIME_Workspace"
OUT = os.path.join(ROOT, "workflows")
DATA = os.path.join(ROOT, "data")
os.makedirs(OUT, exist_ok=True)

NS = 'xmlns="http://www.knime.org/2008/09/XMLConfig" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.knime.org/2008/09/XMLConfig http://www.knime.org/XMLConfig_2008_09.xsd"'
VER = "5.2.0.v202501010000"

def ent(k, t, v):
    return f'    <entry key="{k}" type="{t}" value="{escape(str(v))}"/>'

def cfg_header(key):
    return f'  <config {NS} key="{key}">'

def node_settings(name, factory, model_xml="", ports=1, state="CONFIGURED", bundle="KNIME Base Nodes"):
    port_xml = ""
    for i in range(1, ports + 1):
        port_xml += (f'  <config key="port_{i}">\n'
                     f'    <entry key="index" type="xint" value="{i}"/>\n'
                     f'    <entry key="port_spec_class" type="xstring" value="org.knime.core.data.DataTableSpec"/>\n'
                     f'    <entry key="port_object_class" type="xstring" value="org.knime.core.node.BufferedDataTable"/>\n'
                     f'    <entry key="port_dir_location" type="xstring" value="port_{i}"/>\n'
                     f'  </config>\n')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
{cfg_header('settings.xml')}
{ent('node_file','xstring','settings.xml')}
  <config key="flow_stack"/>
  <config key="internal_node_subsettings">
{ent('memory_policy','xstring','CacheSmallInMemory')}
  </config>
{model_xml}
{ent('customDescription','xstring','')}
{ent('state','xstring',state)}
{ent('factory','xstring',factory)}
{ent('node-name','xstring',name)}
{ent('node-bundle-name','xstring',bundle)}
{ent('node-bundle-symbolic-name','xstring','org.knime.base')}
{ent('node-bundle-vendor','xstring','KNIME AG, Zurich, Switzerland')}
{ent('node-feature-name','xstring','KNIME Base nodes')}
{ent('node-feature-symbolic-name','xstring','org.knime.features.base.feature.group')}
{ent('node-feature-vendor','xstring','KNIME AG, Zurich, Switzerland')}
  <config key="factory_settings"/>
{ent('name','xstring',name)}
{ent('hasContent','xboolean','false')}
{ent('isInactive','xboolean','false')}
  <config key="ports">
{port_xml}  </config>
  <config key="filestores">
{ent('file_store_location','xstring','')}
{ent('file_store_id','xstring',str(uuid.uuid4()))}
  </config>
</config>
'''

def model_csvreader(filename):
    path = f"{DATA}\\{filename}".replace("\\", "/")
    return f'''  <config key="model">
    <config key="settings">
      <config key="file_selection_Internals">
{ent('SettingsModelID','xstring','SMID_ReaderFileChooser')}
{ent('EnabledStatus','xboolean','true')}
      </config>
      <config key="file_selection">
        <config key="file_system_chooser__Internals">
{ent('has_fs_port','xboolean','false')}
{ent('overwritten_by_variable','xboolean','false')}
{ent('convenience_fs_category','xstring','LOCAL')}
{ent('relative_to','xstring','knime.workflow.data')}
{ent('mountpoint','xstring','LOCAL')}
{ent('connected_fs','xboolean','true')}
        </config>
        <config key="path">
{ent('location_present','xboolean','true')}
{ent('file_system_type','xstring','LOCAL')}
{ent('path','xstring',path)}
        </config>
        <config key="filter_mode_Internals">
{ent('SettingsModelID','xstring','SMID_FilterMode')}
{ent('EnabledStatus','xboolean','true')}
        </config>
        <config key="filter_mode">
{ent('filter_mode','xstring','FILE')}
{ent('include_subfolders','xboolean','false')}
        </config>
      </config>
{ent('has_column_header','xboolean','true')}
{ent('has_row_id','xboolean','false')}
{ent('support_short_data_rows','xboolean','false')}
{ent('skip_empty_data_rows','xboolean','false')}
{ent('comment_char','xstring','#')}
{ent('column_delimiter','xstring',',')}
{ent('quote_char','xstring','"')}
{ent('quote_escape_char','xstring','"')}
{ent('use_line_break_row_delimiter','xboolean','true')}
{ent('row_delimiter','xstring','%%00010')}
{ent('autodetect_buffer_size','xint','1048576')}
    </config>
    <config key="advanced_settings">
{ent('spec_merge_mode_Internals','xstring','UNION')}
{ent('fail_on_differing_specs','xboolean','true')}
{ent('limit_data_rows_scanned','xboolean','true')}
{ent('max_data_rows_scanned','xlong','10000')}
{ent('quote_option','xstring','REMOVE_QUOTES_AND_TRIM')}
{ent('replace_empty_quotes_with_missing','xboolean','true')}
{ent('thousands_separator','xstring','%%00000')}
{ent('decimal_separator','xstring','.')}
    </config>
    <config key="limit_rows">
{ent('skip_lines','xboolean','false')}
{ent('skip_data_rows','xboolean','false')}
{ent('limit_data_rows','xboolean','false')}
    </config>
    <config key="encoding">
{ent('charset','xstring','')}
    </config>
  </config>'''

def model_mathexpr(expr, newcol, append=True):
    return f'''  <config key="model">
    <config key="expression_Internals">
{ent('SettingsModelID','xstring','SMID_string')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('expression','xstring',expr)}
    <config key="append_column_Internals">
{ent('SettingsModelID','xstring','SMID_boolean')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('append_column','xboolean',str(append).lower())}
{ent('new_column_name','xstring',newcol)}
{ent('convert_to_int','xboolean','false')}
{ent('replaced_column','xstring','')}
  </config>'''

def model_rowfilter(col, value):
    return f'''  <config key="model">
    <config key="filter_config_Internals">
{ent('SettingsModelID','xstring','SMID_RowFilter')}
{ent('EnabledStatus','xboolean','true')}
    </config>
    <config key="filter_config">
{ent('mode','xstring','INCLUDE')}
      <config key="column-filter">
{ent('type','xstring','INCLUDE')}
{ent('pattern','xstring','')}
{ent('caseSensitive','xboolean','true')}
{ent('isRegex','xboolean','false')}
      </config>
      <config key="term">
{ent('termType','xstring','STRING')}
{ent('colName','xstring',col)}
{ent('comparisonOperator','xstring','EQUAL')}
{ent('value','xstring',value)}
      </config>
{ent('apply_to_all_rows','xboolean','false')}
    </config>
  </config>'''

def model_statistics():
    return f'''  <config key="model">
    <config key="columns_Internals">
{ent('SettingsModelID','xstring','SMID_filterString')}
{ent('EnabledStatus','xboolean','true')}
    </config>
    <config key="columns">
      <config key="InclList">
{ent('array-size','xint','0')}
      </config>
      <config key="ExclList">
{ent('array-size','xint','0')}
      </config>
{ent('keep_all_columns_selected','xboolean','true')}
    </config>
{ent('statistics','xboolean','true')}
{ent('median','xboolean','true')}
{ent('quartiles','xboolean','true')}
  </config>'''

def model_concat():
    return f'''  <config key="model">
{ent('concatenate','xboolean','true')}
{ent('append_suffix','xboolean','false')}
  </config>'''

def model_tableview():
    return '  <config key="model"/>\n'

def model_corr(cols):
    inc = "".join(ent(str(i), 'xstring', c) for i, c in enumerate(cols))
    return f'''  <config key="model">
    <config key="include-list">
{ent('enforce_option','xstring','EnforceInclusion')}
      <config key="included_names">
{ent('array-size','xint',str(len(cols)))}
{inc}
      </config>
    </config>
    <config key="exclude-list">
      <config key="excluded_names">
{ent('array-size','xint','0')}
      </config>
    </config>
{ent('pvalAlternative','xstring','TWO_SIDED')}
{ent('columnPairsFilter','xstring','COMPATIBLE_PAIRS')}
{ent('possibleValuesCount','xint','50')}
  </config>'''

def model_kmeans(cols, k=3):
    inc = "".join(ent(str(i), 'xstring', c) for i, c in enumerate(cols))
    return f'''  <config key="model">
    <config key="nrClusters_Internals">
{ent('SettingsModelID','xstring','SMID_integer')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('nrClusters','xint',str(k))}
    <config key="centroid_initialization_Internals">
{ent('SettingsModelID','xstring','SMID_string')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('centroid_initialization','xstring','RANDOM_INITIALIZATION')}
    <config key="centroid_seeds_Internals">
{ent('SettingsModelID','xstring','SMN_long_seed')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('centroid_seeds','xlong','42')}
{ent('centroid_seeds_BOOL','xboolean','true')}
    <config key="maxNrIterations_Internals">
{ent('SettingsModelID','xstring','SMID_integer')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('maxNrIterations','xint','99')}
    <config key="cfgColmns_Internals">
{ent('SettingsModelID','xstring','SMID_filterString')}
{ent('EnabledStatus','xboolean','true')}
    </config>
    <config key="cfgColmns">
      <config key="InclList">
{ent('array-size','xint',str(len(cols)))}
{inc}
      </config>
      <config key="ExclList">
{ent('array-size','xint','0')}
      </config>
{ent('keep_all_columns_selected','xboolean','false')}
    </config>
    <config key="enableHilite_Internals">
{ent('SettingsModelID','xstring','SMID_boolean')}
{ent('EnabledStatus','xboolean','true')}
    </config>
{ent('enableHilite','xboolean','false')}
  </config>'''

def model_partition(ratio=0.7):
    return f'''  <config key="model">
{ent('split_mode','xstring','RELATIVE')}
{ent('relative_size','xdouble',str(ratio))}
{ent('sampling_method','xstring','RANDOM')}
{ent('seed','xlong','0')}
{ent('use_seed','xboolean','true')}
{ent('stratification','xboolean','false')}
  </config>'''

def model_linreg(target, features):
    inc = "".join(ent(str(i), 'xstring', c) for i, c in enumerate(features))
    return f'''  <config key="model">
{ent('target_column','xstring',target)}
    <config key="include_Internals">
{ent('SettingsModelID','xstring','SMID_filterString')}
{ent('EnabledStatus','xboolean','true')}
    </config>
    <config key="include">
      <config key="InclList">
{ent('array-size','xint',str(len(features)))}
{inc}
      </config>
      <config key="ExclList">
{ent('array-size','xint','0')}
      </config>
{ent('keep_all_columns_selected','xboolean','false')}
    </config>
{ent('offset','xdouble','0')}
{ent('use_offset','xboolean','false')}
{ent('ignore_missing','xboolean','true')}
{ent('first_row','xint','1')}
{ent('row_count','xint','50')}
  </config>'''

def model_predictor():
    return f'''  <config key="model">
{ent('append_column','xboolean','true')}
{ent('new_column_name','xstring','Prediction (Price)')}
{ent('overwrite','xboolean','false')}
  </config>'''

def model_scorer(target, pred):
    return f'''  <config key="model">
{ent('col_reference','xstring',target)}
{ent('col_predicted','xstring',pred)}
{ent('rename_output','xboolean','false')}
{ent('output_column_name','xstring','Scorer')}
{ent('output_flow_variables','xboolean','false')}
{ent('flow_variable_prefix','xstring','score_')}
  </config>'''

# ------------------------------------------------------------------
# Definisi workflow
# ------------------------------------------------------------------
F_CSV = "org.knime.base.node.io.filehandling.csv.reader.CSVTableReaderNodeFactory"
F_MATH = "org.knime.ext.jep.JEPNodeFactory"
F_FILTER = "org.knime.base.node.preproc.filter.row.RowFilterNodeFactory"
F_STAT = "org.knime.base.node.statsstatistics.StatisticsNodeFactory"
F_CONCAT = "org.knime.base.node.util.concat.ConcatenateNodeFactory"
F_VIEW = "org.knime.base.node.io.tableview.TableViewNodeFactory"
F_CORR = "org.knime.base.node.preproc.correlation.compute2.CorrelationCompute2NodeFactory"
F_KMEANS = "org.knime.base.node.mine.cluster.kmeans.ClusterNodeFactory2"
F_PART = "org.knime.base.node.preproc.partition.PartitionNodeFactory"
F_LINREG = "org.knime.base.node.mine.regression.linear2.learner.LinReg2LearnerNodeFactory2"
F_PRED = "org.knime.base.node.mine.regression.linear2.predict.LinReg2PredictorNodeFactory2"
F_SCORE = "org.knime.base.node.mine.scorer.numeric.NumericScorerNodeFactory"

workflows = {}

workflows["01_IQR_Outlier_Penjualan"] = {
    "nodes": [
        ("CSV Reader", F_CSV, model_csvreader("Sales_Data.csv"), 1),
        ("Math Formula", F_MATH, model_mathexpr('if($Revenue$ > 4050, "OUTLIER", "NORMAL")', "IQR_Flag"), 1),
        ("Row Filter", F_FILTER, model_rowfilter("IQR_Flag", "NORMAL"), 1),
        ("Statistics", F_STAT, model_statistics(), 1),
        ("Statistics", F_STAT, model_statistics(), 1),
        ("Concatenate", F_CONCAT, model_concat(), 1),
        ("Table View", F_VIEW, model_tableview(), 1),
    ],
    "connections": [(1,2,1,1),(1,4,1,1),(2,3,1,1),(3,5,1,1),(4,6,1,1),(5,6,1,2),(6,7,1,1)],
}

workflows["02_Linear_Correlation_Kinerja"] = {
    "nodes": [
        ("CSV Reader", F_CSV, model_csvreader("Employee_Performance.csv"), 1),
        ("Linear Correlation", F_CORR, model_corr(["Age","Experience","Training_Hours","Projects","Performance"]), 3),
        ("Table View", F_VIEW, model_tableview(), 1),
    ],
    "connections": [(1,2,1,1),(2,3,1,1)],
}

workflows["03_KMeans_Segmentasi_Pelanggan"] = {
    "nodes": [
        ("CSV Reader", F_CSV, model_csvreader("Customer_Segmentation.csv"), 1),
        ("k-Means", F_KMEANS, model_kmeans(["Age","Income","Spending_Score"], 3), 3),
        ("Table View", F_VIEW, model_tableview(), 1),
    ],
    "connections": [(1,2,1,1),(2,3,1,1)],
}

workflows["04_Regresi_House_Price"] = {
    "nodes": [
        ("CSV Reader", F_CSV, model_csvreader("House_Price.csv"), 1),
        ("Partitioning", F_PART, model_partition(0.7), 2),
        ("Linear Regression Learner", F_LINREG, model_linreg("Price", ["Size_m2","Rooms","Distance_to_City"]), 2),
        ("Linear Regression Predictor", F_PRED, model_predictor(), 1),
        ("Numeric Scorer", F_SCORE, model_scorer("Price","Prediction (Price)"), 1),
        ("Table View", F_VIEW, model_tableview(), 1),
    ],
    "connections": [(1,2,1,1),(2,3,1,1),(2,4,2,1),(3,4,1,2),(4,5,1,1),(5,6,1,1)],
}

workflows["05_WhatIf_Produksi"] = {
    "nodes": [
        ("CSV Reader", F_CSV, model_csvreader("Production.csv"), 1),
        ("Math Formula", F_MATH, model_mathexpr("$Revenue$ - $Cost$", "Profit"), 1),
        ("Math Formula", F_MATH, model_mathexpr("$Revenue$ - ($Cost$ * 1.1)", "Profit_Simulasi"), 1),
        ("Table View", F_VIEW, model_tableview(), 1),
    ],
    "connections": [(1,2,1,1),(2,3,1,1),(3,4,1,1)],
}

# ------------------------------------------------------------------
# Generator workflow.knime
# ------------------------------------------------------------------
def build_workflow_knime(nodes):
    node_xml = ""
    for i, (name, factory, _, _) in enumerate(nodes, 1):
        x = 80 + (i - 1) * 170
        y = 120 + (i % 2) * 130
        node_xml += f'''    <config key="node_{i}">
{ent('id','xint',str(i))}
{ent('node_settings_file','xstring',f'{name} (#{i})/settings.xml')}
{ent('node_is_meta','xboolean','false')}
{ent('node_type','xstring','NativeNode')}
{ent('ui_classname','xstring','org.knime.core.node.workflow.NodeUIInformation')}
      <config key="ui_settings">
        <config key="extrainfo.node.bounds">
{ent('array-size','xint','4')}
{ent('0','xint',str(x))}
{ent('1','xint',str(y))}
{ent('2','xint','110')}
{ent('3','xint','84')}
        </config>
      </config>
    </config>
'''
    conn_xml = ""
    for j, (src, dst, sp, dp) in enumerate(workflows_current["connections"]):
        conn_xml += f'''    <config key="connection_{j}">
{ent('sourceID','xint',str(src))}
{ent('destID','xint',str(dst))}
{ent('sourcePort','xint',str(sp))}
{ent('destPort','xint',str(dp))}
{ent('ui_classname','xstring','org.knime.core.node.workflow.ConnectionUIInformation')}
      <config key="ui_settings">
{ent('extrainfo.conn.bendpoints_size','xint','0')}
      </config>
    </config>
'''
    return f'''<?xml version="1.0" encoding="UTF-8"?>
{cfg_header('workflow.knime')}
{ent('created_by','xstring',VER)}
{ent('created_by_nightly','xboolean','false')}
{ent('version','xstring','5.2.0')}
{ent('name','xstring','')}
  <config key="authorInformation">
{ent('authored-by','xstring','Agus Salim')}
{ent('authored-when','xstring','2026-11-28 00:00:00 +0700')}
{ent('lastEdited-by','xstring','Agus Salim')}
{ent('lastEdited-when','xstring','2026-11-28 00:00:00 +0700')}
  </config>
{ent('customDescription','xstring','')}
{ent('state','xstring','CONFIGURED')}
  <config key="workflow_credentials"/>
  <config key="nodes">
{node_xml}  </config>
  <config key="connections">
{conn_xml}  </config>
  <config key="workflow_editor_settings">
{ent('workflow.editor.snapToGrid','xboolean','true')}
{ent('workflow.editor.ShowGrid','xboolean','true')}
{ent('workflow.editor.gridX','xint','20')}
{ent('workflow.editor.gridY','xint','20')}
{ent('workflow.editor.zoomLevel','xdouble','1.0')}
{ent('workflow.editor.curvedConnections','xboolean','false')}
{ent('workflow.editor.connectionWidth','xint','1')}
  </config>
</config>
'''

for wf_name, wf in workflows.items():
    workflows_current = wf
    path = os.path.join(OUT, wf_name + ".knwf")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("workflow.knime", build_workflow_knime(wf["nodes"]))
        for i, (name, factory, model, ports) in enumerate(wf["nodes"], 1):
            folder = f"{name} (#{i})"
            z.writestr(f"{folder}/settings.xml", node_settings(name, factory, model, ports))
    print(f"Dibuat: {path} ({os.path.getsize(path)} bytes)")

print("\nSelesai membuat 5 workflow KNIME.")
