import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { motion } from "framer-motion";
import { FaArrowLeft, FaMicrophone, FaVolumeUp, FaPlay, FaMapMarkerAlt, FaComments } from "react-icons/fa";
import apiClient from "../api/client";
import LoadingDots from "../components/LoadingDots";

function PlacePage() {
  const { slug } = useParams();
  const navigate = useNavigate();

  const [place, setPlace] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // AI Guide state
  const [explanation, setExplanation] = useState(null);
  const [explainLoading, setExplainLoading] = useState(false);

  // Audio narration state
  const [audioUrl, setAudioUrl] = useState(null);
  const [narrateLoading, setNarrateLoading] = useState(false);

  // Ask AI state
  const [question, setQuestion] = useState("");
  const [chatHistory, setChatHistory] = useState([]); // [{question, answer}]
  const [askLoading, setAskLoading] = useState(false);

  // Active section toggle (map / ask) - keeps page from feeling cluttered
  const [activePanel, setActivePanel] = useState(null); // null | "map" | "ask"

  useEffect(() => {
    setLoading(true);
    setPlace(null);
    setExplanation(null);
    setAudioUrl(null);
    setChatHistory([]);
    setActivePanel(null);

    apiClient
      .get(`/places/${slug}`)
      .then((res) => setPlace(res.data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [slug]);

  const handleAIGuide = async () => {
    setExplainLoading(true);
    try {
      const res = await apiClient.post("/explain", { place: slug });
      setExplanation(res.data.explanation);
    } catch (err) {
      console.error("AI Guide error:", err.response?.data || err.message);
      setExplanation("Sorry, the AI guide couldn't generate an explanation right now.");
    } finally {
      setExplainLoading(false);
    }
  };

  const handleListen = async () => {
    const textToNarrate = explanation || place?.description;
    if (!textToNarrate) return;

    setNarrateLoading(true);
    try {
      const res = await apiClient.post("/narrate", { text: textToNarrate });
      setAudioUrl(`http://localhost:8000${res.data.audio_url}`);
    } catch (err) {
      alert("Narration failed. Please try again.");
    } finally {
      setNarrateLoading(false);
    }
  };

  const handleAsk = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    const currentQuestion = question;
    setQuestion("");
    setAskLoading(true);

    try {
      const res = await apiClient.post("/ask", { place: slug, question: currentQuestion });
      setChatHistory((prev) => [...prev, { question: currentQuestion, answer: res.data.answer }]);
    } catch (err) {
      setChatHistory((prev) => [
        ...prev,
        { question: currentQuestion, answer: "Sorry, I couldn't process that question." },
      ]);
    } finally {
      setAskLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center">
        <LoadingDots text="Loading place..." />
      </div>
    );
  }

  if (error || !place) {
    return (
      <div className="min-h-screen bg-background flex flex-col items-center justify-center gap-4">
        <p className="text-red-600 font-body">Could not load this place.</p>
        <button onClick={() => navigate("/")} className="text-accentblue underline">
          Back to home
        </button>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Back button */}
      <div className="px-6 pt-6 max-w-5xl mx-auto">
        <button
          onClick={() => navigate("/")}
          className="flex items-center gap-2 text-darkbrown hover:text-gold transition-colors font-body text-sm"
        >
          <FaArrowLeft /> Back to all places
        </button>
      </div>

      {/* Hero image */}
      <div className="max-w-5xl mx-auto px-6 mt-4">
        <img
          src={place.image_urls[0]}
          alt={place.name}
          className="w-full h-72 md:h-96 object-cover rounded-2xl shadow-lg"
        />
      </div>

      {/* Title */}
      <div className="max-w-5xl mx-auto px-6 mt-6">
        <h1 className="font-heading text-3xl md:text-4xl text-darkbrown">{place.name}</h1>
        <p className="font-body text-accentblue mt-1">
          {place.city}, {place.province} {place.year_built && `• ${place.year_built}`}
        </p>
      </div>

      {/* Action buttons */}
      <div className="max-w-5xl mx-auto px-4 md:px-6 mt-6 flex flex-wrap gap-2 md:gap-3">
        <ActionButton icon={<FaMicrophone />} label="AI Guide" onClick={handleAIGuide} loading={explainLoading} />
        <ActionButton icon={<FaVolumeUp />} label="Listen" onClick={handleListen} loading={narrateLoading} />
        {place.video_id && (
          <ActionButton
            icon={<FaPlay />}
            label="Watch Video"
            onClick={() => setActivePanel(activePanel === "video" ? null : "video")}
          />
        )}
        <ActionButton
          icon={<FaMapMarkerAlt />}
          label="Map"
          onClick={() => setActivePanel(activePanel === "map" ? null : "map")}
        />
        <ActionButton
          icon={<FaComments />}
          label="Ask AI"
          onClick={() => setActivePanel(activePanel === "ask" ? null : "ask")}
        />
      </div>

      {/* AI Guide output */}
      {(explainLoading || explanation) && (
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className="max-w-5xl mx-auto px-6 mt-6"
        >
          <div className="bg-white rounded-xl p-5 border border-sand shadow-sm">
            <p className="font-heading text-sm text-gold mb-2">AI Tour Guide</p>
            {explainLoading ? (
              <LoadingDots text="Consulting the archives..." />
            ) : (
              <p className="font-body text-darkbrown leading-relaxed">{explanation}</p>
            )}
          </div>
        </motion.div>
      )}

      {/* Audio player */}
      {(narrateLoading || audioUrl) && (
        <div className="max-w-5xl mx-auto px-6 mt-4">
          {narrateLoading ? (
            <LoadingDots text="Preparing narration..." />
          ) : (
            <audio controls autoPlay src={audioUrl} className="w-full">
              Your browser does not support audio playback.
            </audio>
          )}
        </div>
      )}

      {/* Video panel */}
      {activePanel === "video" && place.video_id && (
        <div className="max-w-5xl mx-auto px-6 mt-6">
          <div className="aspect-video rounded-xl overflow-hidden shadow-md">
            <iframe
              className="w-full h-full"
              src={`https://www.youtube.com/embed/${place.video_id}`}
              title={`${place.name} video`}
              allowFullScreen
            />
          </div>
        </div>
      )}

      {/* Map panel */}
      {activePanel === "map" && (
        <div className="max-w-5xl mx-auto px-6 mt-6">
          <div className="aspect-video rounded-xl overflow-hidden shadow-md">
            <iframe
              className="w-full h-full"
              src={`https://maps.google.com/maps?q=${place.latitude},${place.longitude}&z=14&output=embed`}
              title={`${place.name} map`}
            />
          </div>
        </div>
      )}

      {/* Ask AI panel */}
      {activePanel === "ask" && (
        <div className="max-w-5xl mx-auto px-6 mt-6">
          <div className="bg-white rounded-xl p-5 border border-sand shadow-sm">
            <p className="font-heading text-sm text-gold mb-3">Ask AI about {place.name}</p>

            <div className="space-y-3 mb-4 max-h-72 overflow-y-auto">
              {chatHistory.map((entry, idx) => (
                <div key={idx} className="space-y-1">
                  <p className="font-body text-sm font-semibold text-darkbrown">Q: {entry.question}</p>
                  <p className="font-body text-sm text-gray-700">{entry.answer}</p>
                </div>
              ))}
              {askLoading && <LoadingDots text="Thinking..." />}
            </div>

            <form onSubmit={handleAsk} className="flex gap-2">
              <input
                type="text"
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder={`Ask about ${place.name}...`}
                className="flex-grow border border-sand rounded-lg px-3 py-2 text-sm font-body focus:outline-none focus:ring-2 focus:ring-gold"
                disabled={askLoading}
              />
              <button
                type="submit"
                disabled={askLoading}
                className="px-4 py-2 bg-accentblue text-white rounded-lg text-sm font-medium hover:bg-darkbrown transition-colors disabled:opacity-50"
              >
                Ask
              </button>
            </form>
          </div>
        </div>
      )}

      {/* History section */}
      <div className="max-w-5xl mx-auto px-6 mt-10">
        <h2 className="font-heading text-2xl text-darkbrown mb-3">History</h2>
        <p className="font-body text-gray-700 leading-relaxed whitespace-pre-line">{place.history}</p>
      </div>

      {/* Interesting Facts */}
      <div className="max-w-5xl mx-auto px-6 mt-10">
        <h2 className="font-heading text-2xl text-darkbrown mb-3">Interesting Facts</h2>
        <ul className="space-y-2">
          {place.interesting_facts.map((fact, idx) => (
            <li key={idx} className="font-body text-gray-700 flex gap-2">
              <span className="text-gold">●</span> {fact}
            </li>
          ))}
        </ul>
      </div>

      {/* Image gallery (the other 2 images) */}
      {place.image_urls.length > 1 && (
        <div className="max-w-5xl mx-auto px-6 mt-10 grid grid-cols-2 gap-4">
          {place.image_urls.slice(1).map((url, idx) => (
            <img key={idx} src={url} alt={`${place.name} ${idx + 2}`} className="w-full h-48 object-cover rounded-xl shadow-sm" />
          ))}
        </div>
      )}

      <footer className="text-center py-8 mt-10 text-sm text-gray-500 border-t border-sand">
        Built by Malik Ahsan Nasar — Pakistan Heritage Explorer AI
      </footer>
    </div>
  );
}

function ActionButton({ icon, label, onClick, loading }) {
  return (
    <button
      onClick={onClick}
      disabled={loading}
      className="flex items-center gap-2 px-3 md:px-4 py-2 bg-white border border-sand rounded-lg text-xs md:text-sm font-medium text-darkbrown hover:bg-gold hover:text-white hover:border-gold transition-colors disabled:opacity-50 whitespace-nowrap"
    >
      {icon} {label}
    </button>
  );
}

export default PlacePage;