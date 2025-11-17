Q.1). Build a bot which provides all the information related to you in college [10 Marks ]


from flask import Flask, request, jsonify
app = Flask(__name__)
college_info = {
    "name": "Your College",
    "location": "City, Country",
    "courses": ["Computer Science", "Electrical Engineering", "Business Administration"],
    "contact_email": "contact@college.edu",
    "website": "https://www.college.edu",
}
@app.route('/get_college_info', methods=['POST'])
def get_college_info():
    data = request.get_json()
    if 'query' in data:
        query = data['query'].lower()
        if query == 'all':
            return jsonify(college_info)
        elif query in college_info:
            return jsonify({query: college_info[query]})
        else:
            return jsonify({"error": "Invalid query. Available queries: all, name, location, courses, contact_email, website"})
    else:
        return jsonify({"error": "Query parameter 'query' is missing."})
if __name__ == '__main__':
    app.run(port=5000)


