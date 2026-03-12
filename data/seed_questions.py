from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["adaptive_test_db"]

questions = [

{
"question":"5 + 7 = ?",
"options":["10","11","12","13"],
"correct_answer":"12",
"difficulty":0.2,
"topic":"Algebra",
"tags":["addition"]
},

{
"question":"9 × 8 = ?",
"options":["72","64","81","70"],
"correct_answer":"72",
"difficulty":0.3,
"topic":"Algebra",
"tags":["multiplication"]
},

{
"question":"Square root of 81?",
"options":["7","8","9","10"],
"correct_answer":"9",
"difficulty":0.3,
"topic":"Algebra",
"tags":["square-root"]
},

{
"question":"15 × 6 = ?",
"options":["80","90","85","75"],
"correct_answer":"90",
"difficulty":0.4,
"topic":"Algebra",
"tags":["multiplication"]
},

{
"question":"What is 20% of 200?",
"options":["20","30","40","50"],
"correct_answer":"40",
"difficulty":0.4,
"topic":"Arithmetic",
"tags":["percentage"]
},

{
"question":"12² = ?",
"options":["124","144","134","154"],
"correct_answer":"144",
"difficulty":0.5,
"topic":"Algebra",
"tags":["power"]
},

{
"question":"If x + 5 = 12, find x",
"options":["5","6","7","8"],
"correct_answer":"7",
"difficulty":0.5,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"25% of 80?",
"options":["10","20","25","30"],
"correct_answer":"20",
"difficulty":0.5,
"topic":"Arithmetic",
"tags":["percentage"]
},

{
"question":"If 3x = 18, find x",
"options":["3","4","5","6"],
"correct_answer":"6",
"difficulty":0.6,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"45 ÷ 9 = ?",
"options":["4","5","6","7"],
"correct_answer":"5",
"difficulty":0.6,
"topic":"Arithmetic",
"tags":["division"]
},

{
"question":"Area of square with side 6?",
"options":["36","30","24","42"],
"correct_answer":"36",
"difficulty":0.6,
"topic":"Geometry",
"tags":["area"]
},

{
"question":"What is 7²?",
"options":["42","49","56","36"],
"correct_answer":"49",
"difficulty":0.6,
"topic":"Algebra",
"tags":["power"]
},

{
"question":"50% of 120?",
"options":["40","50","60","70"],
"correct_answer":"60",
"difficulty":0.7,
"topic":"Arithmetic",
"tags":["percentage"]
},

{
"question":"Perimeter of square side 8?",
"options":["16","24","32","40"],
"correct_answer":"32",
"difficulty":0.7,
"topic":"Geometry",
"tags":["perimeter"]
},

{
"question":"If 5x = 25 find x",
"options":["3","4","5","6"],
"correct_answer":"5",
"difficulty":0.7,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"10² + 5 = ?",
"options":["100","105","110","95"],
"correct_answer":"105",
"difficulty":0.8,
"topic":"Algebra",
"tags":["power"]
},

{
"question":"Cube of 4?",
"options":["64","32","16","48"],
"correct_answer":"64",
"difficulty":0.8,
"topic":"Algebra",
"tags":["cube"]
},

{
"question":"What is 15% of 300?",
"options":["35","40","45","50"],
"correct_answer":"45",
"difficulty":0.8,
"topic":"Arithmetic",
"tags":["percentage"]
},

{
"question":"Solve: 2x + 6 = 14",
"options":["3","4","5","6"],
"correct_answer":"4",
"difficulty":0.9,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"Area of circle formula?",
"options":["πr²","2πr","πd","r²"],
"correct_answer":"πr²",
"difficulty":0.9,
"topic":"Geometry",
"tags":["formula"]
}

]


db.questions.insert_many(questions)