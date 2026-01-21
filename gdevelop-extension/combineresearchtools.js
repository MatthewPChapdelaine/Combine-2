/**
 * Combine Research Extension - Runtime Implementation
 * GDevelop 5 Extension for loading modular expansion pack content
 */

gdjs.evtsExt__CombineResearch = gdjs.evtsExt__CombineResearch || {};

/**
 * Global expansion pack storage
 */
gdjs.evtsExt__CombineResearch._expansionPacks = [];
gdjs.evtsExt__CombineResearch._loadedExpansions = new Map();

/**
 * Load all expansion pack metadata
 */
gdjs.evtsExt__CombineResearch.LoadAllExpansions = function(runtimeScene) {
  // In a real implementation, this would load from the expansions folder
  // For now, we'll embed the metadata directly
  gdjs.evtsExt__CombineResearch._expansionPacks = [
    {
      id: 1,
      title: "Philosophical Inquiry into AI Consciousness and Sentience Potential",
      discipline: "Philosophy of Mind, Artificial Intelligence, Cognitive Science",
      description: "Phenomenology of artificial consciousness, energy-consciousness correlations, and sentience benchmarking"
    },
    {
      id: 2,
      title: "Converting Game Design Document to Functional Code Implementation",
      discipline: "Software Engineering, Game Development, System Design",
      description: "Systematic transformation of design specifications into executable game mechanics"
    },
    {
      id: 3,
      title: "Scaling Machine to $3M Revenue",
      discipline: "Business Strategy, Operations Management, Revenue Optimization",
      description: "Strategic frameworks for scaling a technical service business to multi-million dollar revenue"
    },
    {
      id: 4,
      title: "Converting Document to HTML5 Game",
      discipline: "Web Development, Game Design, Interactive Media",
      description: "Technical implementation of browser-based interactive experiences"
    },
    {
      id: 5,
      title: "Interactive Gamification HTML Interface",
      discipline: "User Experience Design, Gamification, Web Development",
      description: "Designing engaging interactive web interfaces with game-like mechanics"
    },
    {
      id: 6,
      title: "Remix Minimalist Rhyming Clock",
      discipline: "Creative Coding, Time-Based Art, Interactive Design",
      description: "Poetic temporal interfaces combining aesthetics and functionality"
    },
    {
      id: 7,
      title: "Growing Up Early Internet",
      discipline: "Digital Culture, Internet History, Personal Narrative",
      description: "Experiential account of formative years during internet's emergence"
    },
    {
      id: 8,
      title: "Overcoming Self-Imposed Limitations",
      discipline: "Psychology, Personal Development, Cognitive Behavioral Science",
      description: "Identifying and transcending mental constraints on capability and growth"
    },
    {
      id: 9,
      title: "Automated Comic Book Synthesis",
      discipline: "Generative Art, Natural Language Processing, Visual Storytelling",
      description: "Computational systems for automatic comic narrative and visual generation"
    },
    {
      id: 10,
      title: "Personal Assistant Pricing",
      discipline: "Business Strategy, Service Economics, Value-Based Pricing",
      description: "Pricing models and strategies for high-touch personal assistance services"
    },
    {
      id: 11,
      title: "Doctoral-Level Action Plan",
      discipline: "Academic Planning, Research Methodology, Higher Education",
      description: "Strategic framework for pursuing and completing doctoral research"
    },
    {
      id: 12,
      title: "Tardis Warp Core Design Parallels",
      discipline: "Science Fiction, Speculative Engineering, Narrative Analysis",
      description: "Comparative analysis of fictional faster-than-light propulsion systems"
    },
    {
      id: 13,
      title: "High-Performance Linux Machine",
      discipline: "System Administration, Hardware Optimization, Operating Systems",
      description: "Configuration and optimization of Linux systems for maximum performance"
    },
    {
      id: 14,
      title: "Narrative Therapy Fictional Universe",
      discipline: "Psychology, Narrative Medicine, Therapeutic Storytelling",
      description: "Using constructed fictional worlds as frameworks for therapeutic intervention"
    },
    {
      id: 15,
      title: "Udon Calculus Functions VRChat",
      discipline: "Virtual Reality, Programming, Mathematical Visualization",
      description: "Implementing mathematical functions in VRChat's Udon scripting system"
    },
    {
      id: 16,
      title: "Arcade Button GitHub Codespaces",
      discipline: "Hardware Integration, Cloud Development, Physical Computing",
      description: "Connecting physical arcade controls to cloud development environments"
    },
    {
      id: 17,
      title: "Procedural Animation Sailor Moon",
      discipline: "Computer Animation, Procedural Generation, Character Animation",
      description: "Algorithmic approaches to generating magical girl transformation sequences"
    },
    {
      id: 18,
      title: "Creating Digital Artifact",
      discipline: "Digital Preservation, Archival Science, Knowledge Management",
      description: "Methodologies for creating enduring digital knowledge artifacts"
    },
    {
      id: 19,
      title: "Using Real Name Self-Published",
      discipline: "Publishing, Identity Management, Author Platform",
      description: "Considerations for identity disclosure in self-published work"
    },
    {
      id: 20,
      title: "Developer Groups Token Throughput",
      discipline: "Software Engineering, Team Dynamics, Development Operations",
      description: "Optimizing developer productivity metrics in collaborative environments"
    },
    {
      id: 21,
      title: "Art as Combinatorics Code",
      discipline: "Computational Art, Combinatorial Design, Creative Coding",
      description: "Exploring artistic expression through combinatorial algorithmic processes"
    }
  ];
};

/**
 * Get the total count of expansion packs
 */
gdjs.evtsExt__CombineResearch.GetExpansionCount = function() {
  return gdjs.evtsExt__CombineResearch._expansionPacks.length;
};

/**
 * Get expansion title by ID
 */
gdjs.evtsExt__CombineResearch.GetExpansionTitle = function(expansionID) {
  const expansion = gdjs.evtsExt__CombineResearch._expansionPacks.find(
    e => e.id === expansionID
  );
  return expansion ? expansion.title : "";
};

/**
 * Get expansion discipline by ID
 */
gdjs.evtsExt__CombineResearch.GetExpansionDiscipline = function(expansionID) {
  const expansion = gdjs.evtsExt__CombineResearch._expansionPacks.find(
    e => e.id === expansionID
  );
  return expansion ? expansion.discipline : "";
};

/**
 * Get expansion description by ID
 */
gdjs.evtsExt__CombineResearch.GetExpansionDescription = function(expansionID) {
  const expansion = gdjs.evtsExt__CombineResearch._expansionPacks.find(
    e => e.id === expansionID
  );
  return expansion ? expansion.description : "";
};

/**
 * ContentNavigator Behavior Runtime
 */
gdjs.evtsExt__CombineResearch.ContentNavigator = class ContentNavigator extends gdjs.RuntimeBehavior {
  constructor(instanceContainer, behaviorData, owner) {
    super(instanceContainer, behaviorData, owner);
    
    this._currentExpansionID = 0;
    this._currentTitle = "";
    this._currentDescription = "";
    this._currentDiscipline = "";
    this._currentContent = "";
    this._expansionsPath = behaviorData.ExpansionsPath || "../expansions";
    this._isLoaded = false;
  }

  updateFromBehaviorData(oldBehaviorData, newBehaviorData) {
    if (oldBehaviorData.ExpansionsPath !== newBehaviorData.ExpansionsPath) {
      this._expansionsPath = newBehaviorData.ExpansionsPath;
    }
    return true;
  }

  onDeActivate() {}
  onDestroy() {}

  doStepPreEvents(instanceContainer) {}
  doStepPostEvents(instanceContainer) {}

  /**
   * Load an expansion pack by ID
   */
  LoadExpansionPack(expansionID) {
    const expansion = gdjs.evtsExt__CombineResearch._expansionPacks.find(
      e => e.id === expansionID
    );
    
    if (expansion) {
      this._currentExpansionID = expansionID;
      this._currentTitle = expansion.title;
      this._currentDescription = expansion.description;
      this._currentDiscipline = expansion.discipline;
      this._isLoaded = true;
      
      // In a real implementation, this would load content from file
      // For now, we simulate it
      this._currentContent = `# ${expansion.title}\n\n` +
                            `**Discipline:** ${expansion.discipline}\n\n` +
                            `${expansion.description}\n\n` +
                            `[Content would be loaded from expansion pack files]`;
    } else {
      this._isLoaded = false;
    }
  }

  /**
   * Get the current title
   */
  GetCurrentTitle() {
    return this._currentTitle;
  }

  /**
   * Get the current description
   */
  GetCurrentDescription() {
    return this._currentDescription;
  }

  /**
   * Get the current discipline
   */
  GetCurrentDiscipline() {
    return this._currentDiscipline;
  }

  /**
   * Get the current content
   */
  GetCurrentContent() {
    return this._currentContent;
  }

  /**
   * Check if an expansion is loaded
   */
  IsLoaded() {
    return this._isLoaded;
  }
};

// Register the behavior
gdjs.registerBehavior(
  "CombineResearch::ContentNavigator",
  gdjs.evtsExt__CombineResearch.ContentNavigator
);
