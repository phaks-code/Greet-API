from flask import Blueprint,render_template,request,jsonify

web=Blueprint("web",__name__)

@web.route("/")
def home():
    return render_template("greet.html")

@web.route("/greeting",methods=["POST"])
def greeting():
    data=request.get_json()
    name=data["name"]
    
    name=str(name)
    if name=="":
        return jsonify({
            "error":"Please insert your name to continue"
            })
    message=f"Hello {name}, nice to meet you!"
    return jsonify({
        "result":message
        })
    
