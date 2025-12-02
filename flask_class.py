from flask.views import MethodView

app = flask(__name__)

class MyView(View):
    def dispatch_request(self):
        return "Hello from MyView!"

app.add_url_rule('/my-view', view_func=MyView.as_view('my_view_endpoint'))

if __name__ == '__main__':
    app.run(debug=True)