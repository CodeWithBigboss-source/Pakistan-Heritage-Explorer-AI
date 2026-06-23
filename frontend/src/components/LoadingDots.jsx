function LoadingDots({ text }) {
  return (
    <div className="flex items-center gap-2 text-accentblue font-body text-sm py-2">
      <span className="flex gap-1">
        <span className="w-2 h-2 bg-gold rounded-full animate-bounce [animation-delay:-0.3s]"></span>
        <span className="w-2 h-2 bg-gold rounded-full animate-bounce [animation-delay:-0.15s]"></span>
        <span className="w-2 h-2 bg-gold rounded-full animate-bounce"></span>
      </span>
      {text}
    </div>
  );
}

export default LoadingDots;