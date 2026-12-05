/* Campaign data. Every entry below is an EXAMPLE to show the format, not a real athlete.
   When real campaigns go live: replace these entries, set example:false, and use a consented photo in img. */
const BAA_CAMPAIGNS = [
  {
    id: "para-sprinter-bihar", example: true, pb: ["PB","400m T54 · 58.9s"],
    title: "Help a para-sprinter from Bihar race at the national championships",
    sport: "Para-athletics", state: "Bihar", gender: "Men", age: 22, level: "State medallist",
    img: "assets/img/ex-para.webp", raised: 78500, supporters: 64, daysLeft: 18,
    story: "He started racing on a borrowed wheelchair three years ago and won state gold in the 400m T54 last season. His racing chair now needs new wheels and tyres, and he has no physio to manage the shoulder pain that comes with heavy training. This campaign covers what he needs to get through the national championships.",
    results: ["State gold, 400m T54", "State silver, 800m T54", "Personal best 400m: 58.9s"],
    goal_note: "Goal: qualify for the national championships final.",
    budget: [
      ["Racing wheelchair wheels and tyres", 38000, "Paid to supplier"],
      ["Travel and stay for the nationals (athlete and escort)", 24000, "Paid to travel agent"],
      ["Physiotherapy, 3 months", 27000, "Paid to physio"],
      ["Nutrition", 15000, "Reimbursed with bills"],
      ["Competition entry fees", 3000, "Reimbursed with bills"]
    ],
    updates: [["Week 2", "New tyres fitted. Back on the track five days a week."], ["Week 1", "Campaign verified and live."]]
  },
  {
    id: "boxer-manipur", example: true, pb: ["State","Champion · 57kg"],
    title: "Get a 19-year-old boxer from Manipur to the senior nationals",
    sport: "Boxing", state: "Manipur", gender: "Women", age: 19, level: "National quarter-finalist",
    img: "assets/img/ex-boxing.webp", raised: 41200, supporters: 37, daysLeft: 26,
    story: "She trains twice a day at a community gym in Imphal and reached the quarter-finals of the youth nationals. Her family farms a small plot and can't cover a residential coaching camp. A focused camp, proper gear and the right diet would give her a real shot at the senior podium.",
    results: ["Youth nationals quarter-finalist", "State champion, 57kg", "North-East zonal gold"],
    goal_note: "Goal: a medal at the senior nationals.",
    budget: [
      ["Residential coaching camp, 6 weeks", 36000, "Paid to academy"],
      ["Gloves, headguard and kit", 12000, "Paid to supplier"],
      ["Travel to the nationals", 18000, "Paid to travel agent"],
      ["Nutrition, approved by a nutritionist", 18000, "Reimbursed with bills"],
      ["Sports psychology, 6 sessions", 8000, "Paid to psychologist"]
    ],
    updates: [["Week 1", "Campaign verified and live. Camp starts next month."]]
  },
  {
    id: "wrestler-maharashtra", example: true, pb: ["2×","State champion U17"],
    title: "Back a 17-year-old wrestler from Kolhapur on his way to the junior nationals",
    sport: "Wrestling", state: "Maharashtra", gender: "Men", age: 17, level: "State champion (U17)",
    img: "assets/img/ex-wrestling.webp", raised: 60500, supporters: 58, daysLeft: 9,
    story: "He has won the state U17 title two years running. Training for the nationals means a strict diet and a full-time academy, which his father, a daily-wage worker, can't afford. His parent has consented to this campaign and approved every detail on it.",
    results: ["State champion U17, two years running", "Bronze, zonal championship"],
    goal_note: "Goal: a podium at the junior nationals.",
    budget: [
      ["Academy fees, 6 months", 30000, "Paid to academy"],
      ["Diet: milk, eggs, dry fruit and supplements", 24000, "Reimbursed with bills"],
      ["Wrestling shoes and singlets", 8000, "Paid to supplier"],
      ["Travel to state and national events", 14000, "Reimbursed with bills"]
    ],
    updates: [["Week 3", "Academy fees paid for the first three months."], ["Week 1", "Campaign verified and live, with guardian consent."]]
  },
  {
    id: "sprinter-kerala", example: true, pb: ["PB","100m · 12.1s"],
    title: "Help a 20-year-old sprinter from Kerala break 12 seconds",
    sport: "Athletics", state: "Kerala", gender: "Women", age: 20, level: "University medallist",
    img: "assets/img/ex-athletics.webp", raised: 22000, supporters: 19, daysLeft: 34,
    story: "She runs 12.1s for the 100m and has been one step from a national-level breakthrough for two seasons. Her coach has a plan to get her under 12 seconds. What's missing is proper spikes, fitness testing and a season of competitions.",
    results: ["Silver, inter-university 100m", "State bronze, 200m", "Personal best 100m: 12.1s"],
    goal_note: "Goal: under 12.0s and a place at the national inter-state meet.",
    budget: [
      ["Coaching fees, 6 months", 30000, "Paid to coach"],
      ["Racing spikes and training shoes", 9000, "Paid to supplier"],
      ["Fitness and speed testing", 6000, "Paid to sports-science lab"],
      ["Competition travel and entry fees", 20000, "Reimbursed with bills"],
      ["Nutrition", 18000, "Reimbursed with bills"]
    ],
    updates: [["Week 1", "Campaign verified and live."]]
  },
  {
    id: "archer-jharkhand", example: true, pb: ["648","70m round score"],
    title: "A recurve bow of his own for a 21-year-old archer from Jharkhand",
    sport: "Archery", state: "Jharkhand", gender: "Men", age: 21, level: "National ranking event finalist",
    img: "assets/img/ex-archery.webp", raised: 112000, supporters: 91, daysLeft: 6,
    story: "He learned on bamboo bows and now shoots with a borrowed recurve that doesn't fit his draw length. With his own equipment and a season of coaching, his coach believes he can make the national camp.",
    results: ["Finalist, national ranking tournament", "State gold, recurve men", "Score of 648 in 70m round"],
    goal_note: "Goal: selection for the national camp.",
    budget: [
      ["Recurve bow, limbs, sight and arrows", 85000, "Paid to supplier"],
      ["Coaching, 6 months", 24000, "Paid to academy"],
      ["Travel to ranking tournaments", 18000, "Paid to travel agent"],
      ["Physiotherapy", 8000, "Paid to physio"]
    ],
    updates: [["Week 4", "Bow ordered from the supplier."], ["Week 2", "80% funded, thanks to 70 supporters."], ["Week 1", "Campaign verified and live."]]
  },
  {
    id: "hockey-odisha", example: true, pb: ["Squad","State senior team"],
    title: "Keep an 18-year-old hockey player from Odisha at her residential academy",
    sport: "Hockey", state: "Odisha", gender: "Women", age: 18, level: "State team player",
    img: "assets/img/ex-hockey.webp", raised: 35000, supporters: 28, daysLeft: 21,
    story: "She plays for the state team and earned a place at a residential academy, but her family can't keep paying the fees. Without support she will have to leave in the middle of the season.",
    results: ["State team, senior women", "Best player, district league"],
    goal_note: "Goal: a full season at the academy and national team trials.",
    budget: [
      ["Residential academy fees, 6 months", 42000, "Paid to academy"],
      ["Stick, shoes and kit", 14000, "Paid to supplier"],
      ["Nutrition", 18000, "Reimbursed with bills"],
      ["Travel to tournaments", 10000, "Reimbursed with bills"]
    ],
    updates: [["Week 1", "Campaign verified and live."]]
  }
];
