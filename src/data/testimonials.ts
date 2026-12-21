// Real student quotes only, supplied by Mr Ivan (Dec 2026), from students' own reviews.
// `quote` is the student's own words; a shortened quote marks the cut with "…".
// The home page shows the first three.
export interface Testimonial { quote: string; who: string; full?: string }
export const TESTIMONIALS: Testimonial[] = [
  { who: 'Adhyyan Chandra, IGCSE Physics', quote: 'Mr Ivan has a great teaching style, and can help you out regardless of your capability in physics. He is the only reason I got an A*.' },
  { who: 'Daniel Yeoh, IGCSE Physics', quote: "Got B in eoy so joined Mr Ivan's class to lock in, afterwards mock A then actual A* -- almost seemed too good to be true" },
  { who: 'Nirvan, IGCSE Physics', quote: 'Not only are his classes fun, making me enjoy physics more, but also informative. This amazing teaching style allowed me to get an A* for my physics Igcse.' },
  { who: 'Anabelle Ng', quote: 'He is also very patient with me especially when I don’t understand new concepts and would explain it to me in different ways until I get it.' },
  { who: 'Kayven Ng, IGCSE Physics', quote: 'His explanations are always clear and easy to understand, and he makes difficult topics feel much simpler.' },
  { who: 'Isabella Mangan', quote: "Sir's classes helped me to develop a passion for physics and pushed my grade to an A*." },
  { who: 'Louis Song Eunchong, IGCSE Physics', quote: 'The classes are never boring, it’s always very funny and interesting.' },
  { who: 'Marcus Chua Jun Han', quote: 'Thank you Mr. Ivan for being the most entertaining and fun science teacher.' },
];
