// The landing page's explanation: four stops on one route, then the promises we keep.
const STOPS = [
  { title: "Paste your server link", text: "Any public MCP server. Add a token if it needs a login." },
  { title: "We read your tools", text: "A safety check and a grade for every description, in seconds. No AI yet." },
  { title: "AI agents try real tasks", text: "AI writes requests a real user would send. Two models try each one." },
  { title: "You see why they fail", text: "Every run traced step by step, with rewritten descriptions, re-tested." },
];

export default function HowItWorks() {
  return (
    <section className="how" aria-labelledby="how-title">
      <h2 id="how-title">From your link to the why, in four stops</h2>
      <ol className="how__route">
        {STOPS.map((stop, i) => (
          <li key={stop.title} className="how__stop">
            <span className="how__n" aria-hidden="true">{i + 1}</span>
            <h3>{stop.title}</h3>
            <p>{stop.text}</p>
          </li>
        ))}
      </ol>
      <div className="promise">
        <h3>What we never do</h3>
        <ul>
          <li>Call a tool that creates, changes, sends or deletes anything.</li>
          <li>Store your server login or your AI key. Both live in memory for one scan.</li>
          <li>Test private or internal addresses.</li>
        </ul>
      </div>
    </section>
  );
}
