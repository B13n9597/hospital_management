from django.shortcuts import render, get_object_or_404

# Create your views here.
patients = [
    {
        "id": 1,
        "name": "Alemu Bekele",
        "age": 45,
        "gender": "Male",
        "disease": "Hypertension",
        "doctor": "Dr. Hana Mekonnen",
        "email": "alemu@example.com",
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d"
    },
    {
        "id": 2,
        "name": "Sara Tadesse",
        "age": 32,
        "gender": "Female",
        "disease": "Diabetes",
        "doctor": "Dr. Selam Molla",
        "email": "sara@example.com",
        "image": "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e"
    },
    {
        "id": 3,
        "name": "Samuel Girma",
        "age": 60,
        "gender": "Male",
        "disease": "Heart Disease",
        "doctor": "Dr. Hana Mekonnen",
        "email": "samuel@example.com",
        "image": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e"
    },
    {
        "id": 4,
        "name": "Mahi Elias",
        "age": 27,
        "gender": "Female",
        "disease": "Asthma",
        "doctor": "Dr. Bereket Teshome",
        "email": "mahi@example.com",
        "image": "https://images.unsplash.com/photo-1506812574058-fc75fa93fead"
    },
    {
        "id": 5,
        "name": "Biruk Solomon",
        "age": 19,
        "gender": "Male",
        "disease": "Food Poisoning",
        "doctor": "Dr. Selam Molla",
        "email": "biruk@example.com",
        "image": "https://images.unsplash.com/photo-1599566150163-29194dcaad36"
    },
    {
        "id": 6,
        "name": "Lily Girma",
        "age": 30,
        "gender": "Female",
        "disease": "Migraine",
        "doctor": "Dr. Bereket Teshome",
        "email": "lily@example.com",
        "image": "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde"
    },
    {
        "id": 7,
        "name": "Nathan Daniel",
        "age": 40,
        "gender": "Male",
        "disease": "Kidney Infection",
        "doctor": "Dr. Hana Mekonnen",
        "email": "nathan@example.com",
        "image": "https://images.unsplash.com/photo-1544005313-94ddf0286df2"
    },
    {
        "id": 8,
        "name": "Selam Tadesse",
        "age": 22,
        "gender": "Female",
        "disease": "Typhoid",
        "doctor": "Dr. Selam Molla",
        "email": "selam@example.com",
        "image": "https://images.unsplash.com/photo-1492562080023-ab3db95bfbce"
    },
    {
        "id": 9,
        "name": "Yonatan Fikre",
        "age": 52,
        "gender": "Male",
        "disease": "Arthritis",
        "doctor": "Dr. Bereket Teshome",
        "email": "yonatan@example.com",
        "image": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d"
    },
    {
        "id": 10,
        "name": "Ruth Kebede",
        "age": 29,
        "gender": "Female",
        "disease": "Flu",
        "doctor": "Dr. Selam Molla",
        "email": "ruth@example.com",
        "image": "https://images.unsplash.com/photo-1517841905240-472988babdf9"
    },
    {
        "id": 11,
        "name": "Miki Habtamu",
        "age": 34,
        "gender": "Male",
        "disease": "Stomach Ulcer",
        "doctor": "Dr. Hana Mekonnen",
        "email": "miki@example.com",
        "image": "https://images.unsplash.com/photo-1527980965255-d3b416303d12"
    },
    {
        "id": 12,
        "name": "Kidus Alemu",
        "age": 25,
        "gender": "Male",
        "disease": "Back Pain",
        "doctor": "Dr. Bereket Teshome",
        "email": "kidus@example.com",
        "image": "https://images.unsplash.com/photo-1524503033411-c9566986fc8f"
    },
    {
        "id": 13,
        "name": "Saron Yohannes",
        "age": 31,
        "gender": "Female",
        "disease": "Anemia",
        "doctor": "Dr. Selam Molla",
        "email": "saron@example.com",
        "image": "https://images.unsplash.com/photo-1520813792240-56fc4a3765a7"
    },
    {
        "id": 14,
        "name": "Brian Stone",
        "age": 49,
        "gender": "Male",
        "disease": "High Cholesterol",
        "doctor": "Dr. Hana Mekonnen",
        "email": "brian@example.com",
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d"
    }
]

def home(request):
    return render(request, 'home.html', {'patients': patients})  # Changed 'obj' to 'patients'

def about(request):
    return render(request, 'about.html')

def patients_detail(request, patients_id):
    # FIXED: Find the specific patient by id
    patient_info = None
    for patient in patients:
        if patient['id'] == patients_id:
            patient_info = patient  # FIXED: Should be patient, not patients
            break
    
    # If patient not found, return 404
    if patient_info is None:
        return render(request, '404.html', {'message': 'Patient not found'})
    
    return render(request, 'patient_detail.html', {'patient': patient_info})  # FIXED: Changed 'pat' to 'patient'

def girls_list(request):
    girls = []
    
    for patient in patients:
        if patient["gender"] == "Female":
            girls.append(patient)
    
    return render(request, 'girls.html', {'girls': girls})

def boys_list(request):
    boys = []
    
    for patient in patients:
        if patient["gender"] == "Male":
            boys.append(patient)
    
    return render(request, 'boys.html', {'boys': boys})

def doctor_filter(request, doctor_name):
    """Filter patients by doctor"""
    doctor_patients = []
    
    for patient in patients:
        if patient["doctor"] == doctor_name:
            doctor_patients.append(patient)
    
    return render(request, 'doctor_patients.html', {
        'patients': doctor_patients,
        'doctor': doctor_name
    })