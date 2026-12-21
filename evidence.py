from flask import request,json,send_file
from settings import *
from toxtrust import flask
import json

# GET EVIDENCE RESULT
@app.route(f'{url_base}{version}evidence_result/<string:endpoint_name>/<string:evidence_name>',methods=['GET'])
@cross_origin()
def getEvidenceResult(endpoint_name,evidence_name):
    success,data = flask.returnComputedResult(endpoint_name,evidence_name)
    return json.dumps({'success':success,'data':data}),200,{'ContentType':'application/json'}

#DELETE EVIDENCE
@app.route(f'{url_base}{version}delete_evidence/<string:endpoint_name>/<string:evidence_name>',methods=['DELETE'])
@cross_origin()
def deleteEvidence(endpoint_name,evidence_name):
    success,data = flask.removeEvidence(endpoint_name,evidence_name)
    return json.dumps({'success':success,'data':data}),200,{'ContentType':'application/json'}

@app.route(f'{url_base}{version}/data_error_plot/<string:endpoint_name>/<string:evidence_name>',methods=["GET"])
@cross_origin()
def getDataErrorPlot(endpoint_name,evidence_name):
    success,data = flask.returnDataErrorPlot(endpoint_name,evidence_name)
    return json.dumps({'success':success,'data':data}),200,{'ContentType':'application/json'}

@app.route(f'{url_base}{version}delete_combination_and_evidence/<string:endpoint_name>',methods=['DELETE'])
@cross_origin()
def deleteCombinationAndEvidence(endpoint_name):
    success,data = flask.deleteCombinationAndEvidence(endpoint_name)
    return json.dumps({'success':success,'data':data}),200,{'ContentType':'application/json'}
