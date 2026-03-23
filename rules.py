rules = {
    # Greeting Rules
    "greeting": {
        "keywords": ["hello", "hi", "hey", "greetings", "welcome"],
        "patterns": [r"^(hello|hi|hey)[\s]*!?$"],
        "priority": 10,
        "responses": [
            "Hello! Welcome to St.Joseph's Institute Of Technology, Chennai. How can I assist you today?",
            "Hi there! What would you like to know about our programs at SJIT Chennai?",
            "Hey! Feel free to ask me anything about admissions, courses, or fees at St.Joseph's Institute Of Technology."
        ]
    },
    
    # Fees & Financial Information
    "fees": {
        "keywords": ["fees", "cost", "price", "tuition", "expensive", "afford", "scholarship"],
        "patterns": [r"(fee|cost|price|tuition)", r"(scholarship|financial aid|fund)"],
        "priority": 8,
        "responses": [
            "At St.Joseph's Institute Of Technology, Chennai, the course fees are:\n• B.Tech: ₹50,000/year\n• B.Sc: ₹40,000/year\n• MBA: ₹1,00,000/year\n\nScholarships are available for deserving students.",
            "SJIT Chennai fee structure: B.Tech (₹50K/year), B.Sc (₹40K/year), MBA (₹1L/year). Merit scholarships offered.",
            "The total fees vary by program at SJIT Chennai. Would you like more info on our scholarship schemes?"
        ]
    },
    
    # Course Information with Specializations
    "courses": {
        "keywords": ["courses", "programs", "degree", "specialization", "major", "curriculum", "what do you offer", "b.tech", "btech", "b.sc", "bsc", "mba"],
        "patterns": [r"(course|program|degree|major)", r"(bachelor|master|undergraduate|postgraduate)", r"(b\.?tech|b\.?sc|mba)"],
        "priority": 8,
        "responses": [
            "St.Joseph's Institute Of Technology, Chennai offers:\n\n📚 B.Tech (Engineering) - 4 years\nSpecializations:\n• Computer Science & Engineering\n• Electronics & Communication Engineering\n• Mechanical Engineering\n• Electrical & Electronics Engineering\n\n📚 B.Sc (Science) - 3 years\n\n📚 MBA (Business) - 2 years",
            "SJIT has diverse B.Tech specializations including CSE, ECE, Mechanical, and EEE. We also offer B.Sc and MBA programs.",
            "B.Tech specializations at SJIT: Computer Science & Engineering, Electronics & Communication, Mechanical, and Electrical & Electronics Engineering. Plus B.Sc and MBA options."
        ]
    },
    
    # Student Strength & Statistics
    "student_info": {
        "keywords": ["student", "strength", "enrollment", "how many students", "total students"],
        "patterns": [r"(how many|total)\s+(student|strength)", r"(student|enrollment)\s+(strength|count)"],
        "priority": 7,
        "responses": [
            "SJIT has a strong student body with approximately 1,200+ students across B.Tech, B.Sc, and MBA programs. We maintain an excellent student-to-faculty ratio for personalized learning.",
            "Our institution enrolls around 1,200+ students annually. We focus on maintaining low teacher-to-student ratios to ensure quality education.",
            "SJIT's student strength is approximately 1,200+ across all programs. We prioritize individual attention through balanced class sizes."
        ]
    },
    
    # Staff & Faculty Details
    "staff": {
        "keywords": ["staff", "faculty", "professor", "teacher", "instructor", "lecturer", "faculty strength"],
        "patterns": [r"(staff|faculty|professor|teacher)\s+(strength|count|details)", r"(how many|total)\s+(staff|faculty|professor)"],
        "priority": 7,
        "responses": [
            "SJIT has a dedicated faculty of 100+ experienced professors and lecturers. Most hold Ph.Ds from reputed institutions. Our support staff ensures smooth campus operations.",
            "Our faculty includes 100+ qualified instructors with expertise in their fields. Many are Ph.D. holders and have industry experience. We also employ 50+ support staff.",
            "SJIT employs 100+ faculty members and 50+ support staff. Our teachers are committed to research, innovation, and student mentoring."
        ]
    },
    
    # About SJIT
    "about": {
        "keywords": ["about", "history", "mission", "vision", "founded", "establish"],
        "patterns": [r"(about|history|mission|vision)", r"(established|founded|since)"],
        "priority": 7,
        "responses": [
            "St.Joseph's Institute Of Technology (SJIT), Chennai is a premier engineering institution. We are AICTE-approved, UGC autonomous, and affiliated with Anna University. SJIT is committed to academic excellence, research, and holistic student development.",
            "SJIT is part of the reputed St. Joseph's Group of Institutions. We focus on quality education, innovation, and preparing students for global careers. Our mission is to develop capable engineers and professionals.",
            "Founded with a vision for excellence, SJIT Chennai combines industry expertise with academic rigor. We foster a culture of research, innovation, and social responsibility."
        ]
    },
    
    # Infrastructure & Facilities
    "infrastructure": {
        "keywords": ["infrastructure", "labs", "classroom", "building", "facility"],
        "patterns": [r"(infrastructure|labs|laboratory|classroom)", r"(modern|state-of-the-art|facilities)"],
        "priority": 7,
        "responses": [
            "SJIT boasts modern infrastructure including:\n• Well-equipped labs for CSE, ECE, Mechanical, and EEE\n• Advanced computing and networking labs\n• Robotics and automation labs\n• Multi-purpose auditoriums and seminar halls\n• Spacious classrooms with smart boards",
            "Our campus includes state-of-the-art laboratories, modern classrooms with AV facilities, and dedicated research centers. All buildings are spacious and designed for collaborative learning.",
            "SJIT infrastructure includes 20+ specialized labs, modern classrooms, high-speed internet, and recreational facilities spread across a 15-acre campus."
        ]
    },
    
    # Library & Learning Resources
    "library": {
        "keywords": ["library", "books", "resources", "e-books", "journals", "database"],
        "patterns": [r"(library|book|e-book|journal|database|resource)"],
        "priority": 7,
        "responses": [
            "SJIT Library Resources:\n• 50,000+ physical books\n• 10,000+ e-books\n• 50+ national and international journals\n• Online databases: IEEE Xplore, Springer, Elsevier\n• Study halls and reading rooms\n• 24/7 digital access",
            "Our library has extensive physical and digital collections. Students get access to academic databases, e-journals, and online platforms for research and learning.",
            "The SJIT library offers 50,000+ books, e-journals, and digital resources. We provide quiet study areas and digital access for research."
        ]
    },
    
    # Sports & Recreation
    "sports": {
        "keywords": ["sports", "recreation", "gym", "football", "cricket", "basketball", "athletic"],
        "patterns": [r"(sports|recreation|gym|fitness|athletic)", r"(cricket|football|basketball|tennis)"],
        "priority": 6,
        "responses": [
            "SJIT Sports Facilities:\n• Olympic-size sports complex\n• Gym and fitness center\n• Basketball and volleyball courts\n• Cricket and football grounds\n• Badminton courts\n• Swimming pool\n• Annual sports festival",
            "We provide comprehensive sports facilities including indoor/outdoor courts, a well-equipped gym, and organized tournaments. Student sports teams compete at state and national levels.",
            "SJIT encourages sports participation with excellent facilities for cricket, football, basketball, volleyball, and fitness. We host annual inter-collegiate tournaments."
        ]
    },
    
    # Student Clubs & Activities
    "clubs": {
        "keywords": ["club", "activity", "society", "cultural", "technical", "event"],
        "patterns": [r"(club|society|activity|event)", r"(cultural|technical|competition)"],
        "priority": 6,
        "responses": [
            "SJIT has 20+ active clubs and societies:\n• Technical: Coding Club, Robotics Club, IoT Lab\n• Cultural: Art Club, Music Club, Drama Club\n• Sports: Cricket, Football, Basketball\n• Leadership: Debate, NSS, Entrepreneurship Club\n• Events: Tech Fest, Cultural Fest, Hackathons",
            "Students can join diverse clubs ranging from technical competitions (hackathons, robotics) to cultural and sports activities. We organize talent nurturing events throughout the year.",
            "SJIT offers multiple platforms for co-curricular engagement: tech competitions, cultural events, sports, and leadership development through clubs and societies."
        ]
    },
    
    # Internship & Industry Collaboration
    "internship": {
        "keywords": ["internship", "industry", "collaboration", "project", "training", "partner"],
        "patterns": [r"(internship|industry|collaboration|training)", r"(company|partner|project)"],
        "priority": 8,
        "responses": [
            "SJIT Internship Program:\n• Mandatory internships in 3rd year (2-3 months)\n• Industry partnerships with 100+ companies\n• Summer internship opportunities\n• Stipend-providing roles available\n• Skill development through industry projects",
            "We have strong ties with tech giants, startups, and diverse organizations. Students get hands-on experience through internships and industry-mentored projects.",
            "SJIT students participate in internships with leading companies. We facilitate skill-based training, mentorship, and career readiness through industry collaborations."
        ]
    },
    
    # Support Services (Medical, Counseling, Grievance)
    "support": {
        "keywords": ["support", "medical", "health", "counseling", "grievance", "redressal", "help"],
        "patterns": [r"(medical|health|counseling|support)", r"(grievance|redressal|complaint)"],
        "priority": 7,
        "responses": [
            "SJIT Student Support Services:\n• 24/7 Health Center with resident doctor and nurse\n• Mental health counseling and career guidance\n• Grievance Redressal Committee responds within 5 days\n• Anti-ragging cell with zero tolerance\n• Women's safety and empowerment cell\n• Hostel support and residential counseling",
            "We ensure student well-being with medical facilities, counseling services, and robust grievance redressal. Our support teams are committed to a safe, inclusive campus environment.",
            "SJIT provides comprehensive support: medical care, mental health counseling, grievance resolution, and women empowerment initiatives."
        ]
    },
    
    # Storage (Transportation, Canteen, etc.)
    "logistics": {
        "keywords": ["transport", "bus", "canteen", "food", "hostel", "dining", "transportation"],
        "patterns": [r"(transport|bus|travel|commute)", r"(canteen|food|dining|meal)"],
        "priority": 6,
        "responses": [
            "SJIT Logistics & Amenities:\n• Campus buses for student commute (routes across Chennai)\n• Well-stocked canteen with healthy meal options\n• Mess facilities in hostels\n• Vending machines for snacks and beverages\n• Parking for vehicles\n• High-speed WiFi across campus",
            "We provide convenient transport via campus buses, quality food at subsidized rates through canteen and hostel mess, and WiFi connectivity throughout campus.",
            "SJIT ensures convenient student life with campus transportation, quality dining options, and modern facilities including high-speed internet."
        ]
    },
    
    # Rules & Regulations
    "rules": {
        "keywords": ["rule", "regulation", "policy", "dress code", "ragging", "conduct"],
        "patterns": [r"(rule|regulation|policy|conduct|code)", r"(ragging|discipline|anti-ragging)"],
        "priority": 6,
        "responses": [
            "SJIT Policies:\n• Zero-tolerance anti-ragging policy\n• Professional dress code for campus\n• Attendance requirement: 80% minimum\n• Code of conduct for students\n• Grievance redressal within 5 days\n• Women security protocols",
            "SJIT maintains strict policies to ensure a safe, professional learning environment. We prohibit ragging and enforce conduct codes. All policies are published on our website.",
            "Campus conduct is governed by academic and disciplinary policies. We emphasize ethics, professionalism, and mutual respect among all community members."
        ]
    },
    
    # About SJIT (continued)
    "alumni": {
        "keywords": ["alumni", "graduate", "ex-student", "network", "success story"],
        "patterns": [r"(alumni|graduate|success story)", r"(network|association|chapter)"],
        "priority": 6,
        "responses": [
            "SJIT Alumni Network:\n• 10,000+ graduates worldwide\n• Active chapters in major cities\n• Guest lectures and mentorship programs\n• Scholarship contributions from alumni\n• LinkedIn and online networking groups\n• Reunion events and get-togethers",
            "Our alumni span top companies globally—Google, Microsoft, Amazon, TCS, Infosys, and startups. They actively mentor current students and contribute to campus development.",
            "SJIT has a thriving alumni community engaged in mentoring, recruiting, and supporting scholarships. Join our network after graduation!"
        ]
    },
    "admission": {
        "keywords": ["admission", "apply", "enroll", "register", "join", "intake", "deadline"],
        "patterns": [r"(admission|apply|register|enroll|join)", r"(how|process|steps|requirements)"],
        "priority": 9,
        "responses": [
            "Admission Process at SJIT Chennai:\n1. Visit our official website\n2. Fill the online application form\n3. Submit required documents\n4. Appear for the entrance exam (if applicable)\n5. Merit-based selection\n\nTypically the deadline is June 30th each year.",
            "You can apply online through the St.Joseph's Institute Of Technology website. The process involves form submission, document verification, and entrance exam.",
            "Step-by-step: Register on the SJIT portal → Fill form → Upload documents → Appear for exam → Await results."
        ]
    },
    
    # Eligibility Requirements
    "eligibility": {
        "keywords": ["eligible", "requirement", "qualify", "criteria", "qualification", "needed"],
        "patterns": [r"(eligible|requirement|qualify|criteria)", r"(b\.?tech|b\.?sc|mba)"],
        "priority": 8,
        "responses": [
            "Eligibility at St.Joseph's Institute Of Technology, Chennai:\n• B.Tech: 12th pass (PCM) with 60%\n• B.Sc: 12th pass with 55%\n• MBA: Bachelor's degree with 50%",
            "Basic requirement for SJIT: 12th pass. For MBA, a bachelor's degree is needed. Percentages vary by program.",
            "Check program-specific eligibility on the SJIT website. Generally: PCM for B.Tech, any stream for B.Sc, graduation for MBA."
        ]
    },
    
    # Contact & Location
    "contact": {
        "keywords": ["contact", "phone", "email", "address", "location", "office", "call us"],
        "patterns": [r"(contact|phone|email|address|location)"],
        "priority": 7,
        "responses": [
            "Contact St.Joseph's Institute Of Technology, Chennai:\n📍 Address: Old Mamallapuram Road, Semmancheri, Chennai, Tamil Nadu 600119\n📧 Email: stjosephstechnology@stjosephstechnology.ac.in\n📱 Phone: +91-44-2450-3132\n🎓 Counselling Code: 1149",
            "You can reach SJIT at +91-44-2450-3132 or email stjosephstechnology@stjosephstechnology.ac.in. Location: Old Mamallapuram Road (OMR), Chennai.",
            "SJIT is located at Old Mamallapuram Road, Semmancheri, Chennai. Call us at 044-2450-3132 or email for more details."
        ]
    },
    
    # Placement Information
    "placement": {
        "keywords": ["placement", "job", "career", "recruit", "internship", "salary", "employment", "opportunity", "work"],
        "patterns": [r"(placement|job|career|intern|salary|recruit|employment)", r"(opportunity|work|position|opening|hire)", r"(how is|tell me about|information on)\s+(job|placement|career)"],
        "priority": 8,
        "responses": [
            "Placement Stats:\n• 95% placement rate\n• Average salary: ₹6.5 LPA\n• Top recruiters: Google, Microsoft, Amazon, TCS, Infosys\n• Internship opportunities in 2nd/3rd year",
            "We have excellent placement records with 95% of students placed. Average CTC is ₹6.5 LPA with internships available.",
            "Our graduates work at leading tech and non-tech companies. Strong placement cell ensures career development."
        ]
    },
    
    # Scholarships & Financial Aid
    "scholarship": {
        "keywords": ["scholarship", "grant", "financial aid", "support", "bursary"],
        "patterns": [r"(scholarship|financial aid|grant|bursary|support)"],
        "priority": 7,
        "responses": [
            "SJIT offers merit-based and need-based scholarships. High-performing students can receive up to 50% fee waiver.",
            "Our financial aid office evaluates applications each semester—contact them at finance@sjit.ac.in for details.",
            "Several government and private scholarships are available. Visit the scholarships section on our website for application deadlines."
        ]
    },
    
    # Faculty Information
    "faculty": {
        "keywords": ["faculty", "professor", "teacher", "staff", "lecturer", "instructor"],
        "patterns": [r"(faculty|professor|teacher|staff|lecturer|instructor)"],
        "priority": 6,
        "responses": [
            "Our faculty are experienced professionals and Ph.D. holders from top universities; you can find full profiles on the SJIT website.",
            "SJIT faculty includes members from industry and academia who lead research and teaching. Each department lists its professors online.",
            "Feel free to ask about specific departments; our instructors are dedicated to student success."
        ]
    },
    
    # Alumni Network
    "alumni": {
        "keywords": ["alumni", "graduate", "ex-student", "old students"],
        "patterns": [r"(alumni|graduate|ex-student|old student)"],
        "priority": 6,
        "responses": [
            "SJIT has an active alumni network with chapters in major cities; graduates often return for guest lectures and mentoring.",
            "Our alumni work at leading companies worldwide and contribute to scholarships, internships, and placements.",
            "You can join the SJIT alumni portal after graduation to stay connected and access career resources."
        ]
    },
    
    # Events & Research
    "events": {
        "keywords": ["event", "seminar", "workshop", "conference", "tech fest", "cultural"],
        "patterns": [r"(event|seminar|workshop|conference|tech fest|cultural)"],
        "priority": 6,
        "responses": [
            "SJIT hosts annual tech fests, seminars, and cultural events. Dates are published on our website and social media.",
            "Research symposiums are held regularly where students showcase projects. Follow @SJITOfficial on Twitter for updates.",
            "From hackathons to career fairs, there’s always something happening on campus—check the events calendar online."
        ]
    },
    
    # Research & Innovation
    "research": {
        "keywords": ["research", "project", "publication", "innovation", "lab"],
        "patterns": [r"(research|project|publication|innovation|lab)"],
        "priority": 6,
        "responses": [
            "SJIT emphasizes research with labs in AI, robotics, and renewable energy; students can collaborate on funded projects.",
            "Faculty and students publish papers in national and international journals. The research office assists with grants.",
            "Innovations from SJIT have won competitions; inquire about joining a research lab through the academic department."
        ]
    },

    
    # Hostel & Campus Life
    "hostel": {
        "keywords": ["hostel", "accommodation", "campus", "amenities", "facility", "dormitory"],
        "patterns": [r"(hostel|accommodation|campus|dorm|facility)"],
        "priority": 7,
        "responses": [
            "Campus Facilities at SJIT Chennai:\n• Separate boys & girls hostels\n• WiFi across campus\n• Library with 50K+ books and digital resources\n• Sports complex, gym, food court\n• Health center operational 24/7",
            "SJIT provides comfortable hostel accommodation with modern amenities. The campus includes sports facilities, a library, and medical center.",
            "Hostel fee at SJIT is ₹60,000/year (approx). Various facilities support student welfare."
        ]
    },
    
    # Accreditation & Approvals
    "accreditation": {
        "keywords": ["accreditation", "approval", "recognition", "autonomous", "aicte", "ugc", "anna university", "nba"],
        "patterns": [r"(accreditation|approval|recognition|autonomous)", r"(aicte|ugc|anna university|nba)"],
        "priority": 6,
        "responses": [
            "SJIT is officially recognized with:\n✓ AICTE Approval\n✓ UGC Autonomous Status\n✓ Anna University Affiliation\n✓ NBA Accreditation\n✓ Counselling Code: 1149",
            "St.Joseph's Institute is AICTE approved, UGC autonomous, and affiliated with Anna University. We hold NBA accreditation for our programs.",
            "SJIT has AICTE approval and UGC autonomous status with NBA accreditation. Our counselling code is 1149."
        ]
    },
    
    # Rankings & Reputation
    "rankings": {
        "keywords": ["ranking", "nirf", "reputation", "award", "achievement"],
        "patterns": [r"(ranking|nirf|achievement|award)"],
        "priority": 6,
        "responses": [
            "SJIT consistently ranks among top engineering institutions in India. Our NIRF rankings reflect our commitment to academic excellence and research.",
            "We are proud of our achievements in rankings and recognition. Check our website for latest NIRF ratings and awards.",
            "SJIT maintains strong rankings in national assessments. Visit our Achievements page for recent recognitions and accolades."
        ]
    },
    
    # Finance Portal (Fee Payment)
    "finance": {
        "keywords": ["fee payment", "online fee", "portal", "payment", "pay", "pay fees"],
        "patterns": [r"(fee payment|online fee|payment|pay fee)", r"(pay.*online|online.*pay)"],
        "priority": 9,
        "responses": [
            "To pay fees online:\n1. Visit: portal.stjosephstechnology.ac.in/portal/feeWeb/login\n2. Log in with your student credentials\n3. Select the term and amount to pay\n4. Enter payment details and confirm\n5. Save your receipt\n\nFor help, contact finance@stjosephstechnology.ac.in or +91-44-2450-3132",
            "You can pay fees securely online via our portal at portal.stjosephstechnology.ac.in/portal/feeWeb/login. Use your student login credentials",
            "Online fee payment is available 24/7. Visit our payment portal or contact the finance office at +91-44-2450-3132 for assistance."
        ]
    },
    
    # Thanks & Goodbye
    "goodbye": {
        "keywords": ["bye", "goodbye", "thanks", "thank you", "see you", "later"],
        "patterns": [r"^(bye|goodbye|thanks|thank you)$"],
        "priority": 5,
        "responses": [
            "Thank you for your interest! Don't hesitate to reach out if you have more questions. Good luck!",
            "You're welcome! Feel free to visit our website or contact us anytime. Have a great day!",
            "Goodbye! We hope to see you at our institution soon. 🎓"
        ]
    },
    
    # Miscellaneous / Help
    "help": {
        "keywords": ["help", "what can you do", "how can you help", "options", "menu", "information"],
        "patterns": [r"(help|what can you do|how can you)"],
        "priority": 6,
        "responses": [
            "I can help with:\n📚 ACADEMICS\n• Courses & Specializations\n• Admission & Eligibility\n• Academic Calendar\n• Faculty & Staff Info\n\n💰 FINANCE\n• Fee Structure & Payment\n• Scholarships\n\n🏢 CAMPUS LIFE\n• About SJIT & History\n• Infrastructure & Labs\n• Library Resources\n• Sports & Recreation\n• Clubs & Activities\n• Hostels & Facilities\n• Canteen & Transport\n• Support Services\n• Rules & Regulations\n\n💼 CAREER\n• Placement Stats\n• Internships\n• Industry Partnerships\n• Alumni Network\n\n📞 OTHER\n• Contact Information\n• Accreditation\n• Rankings\n\nWhich topic interests you?",
            "Ask me about courses, admissions, fees, campus facilities, placements, student life, infrastructure, clubs, sports, internships, or anything about SJIT.",
            "I cover everything: academics (courses, admissions, faculty), campus life (sports, clubs, hostels, canteen), career (placements, internships), and support services."
        ]
    },
    
    # Default/Fallback Response
    "fallback": {
        "keywords": [],
        "patterns": [],
        "priority": 1,
        "responses": [
            "I'm not sure about that. Could you rephrase your question? Try asking about courses, fees, admissions, or placements.",
            "Hmm, I didn't quite understand. Ask me about our programs, application process, or campus facilities.",
            "That's a great question! Can you provide more details? Or try asking about a specific topic like admissions or courses."
        ]
    }
}