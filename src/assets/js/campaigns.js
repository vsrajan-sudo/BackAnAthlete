/* Campaign data. Every entry below is an EXAMPLE to show the format, not a real athlete.
   When real campaigns go live: replace these entries, set example:false, and use a consented photo in img
   (save it in docs/assets/img/photos/). Optional per athlete:
     events    the competitions they'll take part in, from listing through next season: [date, event, place]
     video     a YouTube link or video id: the athlete competing, training, or a message to supporters
     instagram the athlete's Instagram handle (follower counts are never shown) */
const BAA_CAMPAIGNS = [
  {
    id: "sprinter-kerala", example: true, pb: ["PB", "100m · 12.1s"],
    title: "Help a 20-year-old sprinter from Kerala break 12 seconds",
    sport: "Athletics", state: "Kerala", gender: "Women", age: 20, level: "University medallist",
    img: "assets/img/photos/athletics.jpg", raised: 22000, supporters: 19, daysLeft: 34,
    story: "She runs 12.1s for the 100m and has been one step from a national-level breakthrough for two seasons. Her coach has a plan to get her under 12 seconds. What's missing is proper spikes, fitness testing and a season of competitions.",
    results: ["Silver, inter-university 100m", "State bronze, 200m", "Personal best 100m: 12.1s"],
    goal_note: "Goal: under 12.0s and a place at the national inter-state meet.",
    budget: [
      ["Coaching fees, 6 months", 30000, "Paid to coach"],
      ["Racing spikes and training shoes", 9000, "Paid to supplier"],
      ["Fitness and speed testing", 6000, "Paid to sports-science lab"],
      ["Competition travel and entry fees", 20000, "Paid to athlete against bills"],
      ["Nutrition", 18000, "Paid to athlete against bills"]
    ],
    events: [["Feb 2027", "Kerala State Athletics Championships", "Thiruvananthapuram"], ["Apr 2027", "Federation Cup", "To be confirmed"], ["Jun 2027", "National Inter-State Championships", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 1", "Campaign verified and live."]]
  },
  {
    id: "boxer-manipur", example: true, pb: ["State", "Champion · 57kg"],
    title: "Get a 19-year-old boxer from Manipur to the senior nationals",
    sport: "Boxing", state: "Manipur", gender: "Women", age: 19, level: "National quarter-finalist",
    img: "assets/img/photos/boxing.jpg", raised: 41200, supporters: 37, daysLeft: 26,
    story: "She trains twice a day at a community gym in Imphal and reached the quarter-finals of the youth nationals. Her family farms a small plot and can't cover a residential coaching camp. A focused camp, proper gear and the right diet would give her a real shot at the senior podium.",
    results: ["Youth nationals quarter-finalist", "State champion, 57kg", "North-East zonal gold"],
    goal_note: "Goal: a medal at the senior nationals.",
    budget: [
      ["Residential coaching camp, 6 weeks", 36000, "Paid to academy"],
      ["Gloves, headguard and kit", 12000, "Paid to supplier"],
      ["Travel to the nationals", 18000, "Paid to travel agent"],
      ["Nutrition, approved by a nutritionist", 18000, "Paid to athlete against bills"],
      ["Sports psychology, 6 sessions", 8000, "Paid to psychologist"]
    ],
    events: [["Jan 2027", "Manipur State Championship", "Imphal"], ["Mar 2027", "Senior Women's National Championships", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 1", "Campaign verified and live. Camp starts next month."]]
  },
  {
    id: "swimmer-karnataka", example: true, pb: ["PB", "100m free · 59.8s"],
    title: "Pool time and a coach for a 19-year-old swimmer from Belagavi",
    sport: "Swimming", state: "Karnataka", gender: "Women", age: 19, level: "State medallist",
    img: "assets/img/photos/swimming.jpg", raised: 38500, supporters: 33, daysLeft: 22,
    story: "She learned to swim in a village tank and now trains in the only 50m pool in her district, which charges by the hour. She won state silver in the 100m freestyle last season. A season of pool hire, coaching and travel would let her chase a national final.",
    results: ["State silver, 100m freestyle", "State bronze, 50m freestyle", "Personal best 100m: 59.8s"],
    goal_note: "Goal: a national championships final.",
    budget: [
      ["Pool hire, 6 months", 24000, "Paid to pool"],
      ["Coaching, 6 months", 30000, "Paid to coach"],
      ["Racing suit, goggles and caps", 7000, "Paid to supplier"],
      ["Travel and stay for the nationals", 16000, "Paid to athlete against bills"]
    ],
    events: [["Mar 2027", "Karnataka State Aquatic Championships", "Bengaluru"], ["Jul 2027", "Senior National Aquatic Championships", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 2", "Pool hire paid for the first three months."], ["Week 1", "Campaign verified and live."]]
  },
  {
    id: "shuttler-uttar-pradesh", example: true, pb: ["Rank", "State no. 2 · singles"],
    title: "A season on the circuit for an 18-year-old shuttler from Gorakhpur",
    sport: "Badminton", state: "Uttar Pradesh", gender: "Women", age: 18, level: "State no. 2, women's singles",
    img: "assets/img/photos/shuttle.jpg", raised: 52000, supporters: 46, daysLeft: 15,
    story: "She is ranked second in the state in women's singles and trains at a small academy in Gorakhpur. To earn national ranking points she has to play tournaments across the country, and her family can't cover the travel, entry fees and shuttles a full season needs.",
    results: ["Runner-up, state senior ranking tournament", "Quarter-finalist, all-India junior ranking event"],
    goal_note: "Goal: a top-50 national ranking.",
    budget: [
      ["Academy fees, 6 months", 27000, "Paid to academy"],
      ["Rackets, strings and shoes", 14000, "Paid to supplier"],
      ["Shuttles for training", 9000, "Paid to athlete against bills"],
      ["Travel and entry fees, 4 ranking events", 28000, "Paid to athlete against bills"],
      ["Physiotherapy", 6000, "Paid to physio"]
    ],
    events: [["Feb 2027", "All-India Senior Ranking Tournament", "To be confirmed"], ["Apr 2027", "Uttar Pradesh State Championship", "Lucknow"], ["Aug 2027", "All-India Senior Ranking Tournament", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 1", "Campaign verified and live."]]
  },
  {
    id: "lifter-andhra-pradesh", example: true, pb: ["Total", "248kg · 61kg class"],
    title: "Back a 21-year-old weightlifter from Srikakulam on his way to the nationals",
    sport: "Weightlifting", state: "Andhra Pradesh", gender: "Men", age: 21, level: "State champion",
    img: "assets/img/photos/lifting.jpg", raised: 31000, supporters: 27, daysLeft: 28,
    story: "He is the state champion in the 61kg class and trains in a shed gym run by a former lifter. His diet and recovery are what hold him back now: a lifter at his level needs far more protein and physio than his family can manage.",
    results: ["State champion, 61kg", "Total of 248kg", "Fifth, junior nationals"],
    goal_note: "Goal: a podium at the senior nationals.",
    budget: [
      ["Nutrition and supplements, approved by a nutritionist", 30000, "Paid to athlete against bills"],
      ["Physiotherapy, 3 months", 15000, "Paid to physio"],
      ["Lifting shoes and belt", 9000, "Paid to supplier"],
      ["Travel to the nationals", 14000, "Paid to travel agent"]
    ],
    events: [["Mar 2027", "Andhra Pradesh State Championship", "Visakhapatnam"], ["May 2027", "Senior National Weightlifting Championships", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 1", "Campaign verified and live."]]
  },
  {
    id: "shooter-haryana", example: true, pb: ["Score", "574 · 10m air pistol"],
    title: "Range time and a pistol service for a 22-year-old shooter from Haryana",
    sport: "Shooting", state: "Haryana", gender: "Men", age: 22, level: "National championships qualifier",
    img: "assets/img/photos/shooting.jpg", raised: 64000, supporters: 51, daysLeft: 11,
    story: "He shoots 10m air pistol and qualified for the nationals last year with a borrowed pistol. Pellets, range fees and competition travel add up fast. With proper range time and a serviced pistol, his coach expects him to reach the national team trials.",
    results: ["Qualified for the national championships", "State bronze, 10m air pistol", "Best score: 574"],
    goal_note: "Goal: selection for the national team trials.",
    budget: [
      ["Range fees and coaching, 6 months", 36000, "Paid to range"],
      ["Pistol service and grip fitting", 12000, "Paid to supplier"],
      ["Pellets and targets", 15000, "Paid to athlete against bills"],
      ["Travel and entry for the nationals", 18000, "Paid to athlete against bills"]
    ],
    events: [["Feb 2027", "North Zone Shooting Championship", "To be confirmed"], ["May 2027", "National team trials", "To be confirmed"]],
    video: "", instagram: "",
    updates: [["Week 3", "Pistol serviced and fitted."], ["Week 1", "Campaign verified and live."]]
  }
];
