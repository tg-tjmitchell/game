init 1001 python:

    class Anonymous50000_choice(Anonymous50000_variable):
        def __init__(self, variable, variable_name, value, choices=None, custom_action=None):
            super(Anonymous50000_choice, self).__init__(variable, variable_name, value, custom_action)
            self._choices = choices
            self._hovered = False

        @property
        def choices(self):
            return self._choices

        @property
        def hovered(self):
            return self._hovered

        @hovered.setter
        def hovered(self, value):
            self._hovered = value

        def toString(self):
            return self.name + " = " + str(self.value)

        def isChoice(self):
            return True
# BurmeseNinja https://f95zone.to/posts/15484493/reactions Jan 10, 2021 9 24 Nov 28, 2024 Add bookmark #41,099
# I've made a basic mod that lets you play through certain events in the game without grinding. Just want to set some expectations:
# This isn't a complete gallery mod, for a couple reasons. I'm not an experienced Renpy modder - just a player who wants to skip the time-consuming parts.
#  Also, this game is huge with lots of complex event triggers, which makes it hard to include everything (really wish the developer had built in scene gallery mode!).
# Quick heads up - you might see some error messages while using the mod. Don't worry, just click "ignore" and keep playing.
# init -20 python:
#     # Core imports
#     import os
#     import re
#     import time
#     import copy  # Required for deep copying game state
# 
#     # Game-specific constants
#     CHARACTER_RPAS = [
#         'aletta', 'alexis', 'amy', 'angela', 'anna', 'audrey', 'ayesha',
#         'bree', 'camila', 'cassidy', 'emma', 'hanna', 'harmony', 'kleio',
#         'kylie', 'lavish', 'lexi', 'minami', 'morgan', 'palla', 'samantha',
#         'sasha', 'scottie', 'shiori'
#     ]
# 
# init -15 python:
#     # Global state
#     discovered_scenes = {}
#     current_category = None
#     debug_messages = []  # Store debug messages for display
#     
#     def safe_notify(message):
#         """Safely show notification"""
#         try:
#             if renpy.game.context().init_phase:
#                 debug_messages.append(str(message))
#             else:
#                 renpy.notify(str(message))
#         except:
#             debug_messages.append(str(message))
#     
#     class SceneState(NoRollback):
#         """Stores scene state with NoRollback for performance"""
#         def __init__(self):
#             self.previous_state = None
#             self.current_scene = None
#             self.previous_calendar = None
#     
#     # Initialize global scene state
#     if not hasattr(store, '_scene_state'):
#         store._scene_state = SceneState()
#     
#     def save_game_state():
#         """Save current game state before modifying it"""
#         try:
#             state = {
#                 'game': {},
#                 'hero': {},
#                 'chars': [],
#                 'DONE': store.DONE.copy() if hasattr(store, 'DONE') else {},
#                 'DONE_HOUR': store.DONE_HOUR[:] if hasattr(store, 'DONE_HOUR') else []
#             }
#             
#             # Save game state
#             if hasattr(store, 'game'):
#                 for attr in ['room', 'hour', 'season', 'day', 'week_day', 'days_played']:
#                     if hasattr(store.game, attr):
#                         state['game'][attr] = getattr(store.game, attr)
#                         
#                 # Save room states
#                 if hasattr(store.game, 'rooms'):
#                     state['game']['rooms'] = []
#                     for room in store.game.rooms:
#                         room_state = {}
#                         for attr in ['tag', 'available', 'unlocked', 'discovered']:
#                             if hasattr(room, attr):
#                                 room_state[attr] = getattr(room, attr)
#                         state['game']['rooms'].append(room_state)
#             
#             # Save hero state
#             if hasattr(store, 'hero'):
#                 for attr in ['gender', 'stamina', 'activity']:
#                     if hasattr(store.hero, attr):
#                         state['hero'][attr] = getattr(store.hero, attr)
#                 # Save hero stats
#                 for stat in ['charm', 'intelligence', 'strength', 'sexperience']:
#                     if hasattr(store.hero, stat):
#                         state['hero'][stat] = getattr(store.hero, stat)
#             
#             # Save character states
#             if hasattr(store, 'chars'):
#                 for char in store.chars:
#                     if hasattr(char, 'id'):
#                         char_state = {'id': char.id}
#                         # Save basic properties
#                         for attr in ['gender', 'is_active', 'on_date', 'location']:
#                             if hasattr(char, attr):
#                                 char_state[attr] = getattr(char, attr)
#                         # Save stats
#                         for stat in ['love', 'sub', 'corruption', 'rel', 'sexperience']:
#                             if hasattr(char, stat):
#                                 char_state[stat] = getattr(char, stat)
#                         state['chars'].append(char_state)
#             
#             return state
#             
#         except Exception as e:
#             safe_notify(f"Error saving game state: {str(e)}")
#             return None
# 
#     def restore_game_state(state):
#         """Restore game state after playing an event"""
#         try:
#             if not state:
#                 return False
#                 
#             # Restore game state
#             if 'game' in state and hasattr(store, 'game'):
#                 for attr, value in state['game'].items():
#                     if attr != 'rooms':  # Handle rooms separately
#                         setattr(store.game, attr, value)
#                         
#                 # Restore room states
#                 if 'rooms' in state['game'] and hasattr(store.game, 'rooms'):
#                     for saved_room, current_room in zip(state['game']['rooms'], store.game.rooms):
#                         for attr, value in saved_room.items():
#                             if hasattr(current_room, attr):
#                                 setattr(current_room, attr, value)
#             
#             # Restore hero state
#             if 'hero' in state and hasattr(store, 'hero'):
#                 for attr, value in state['hero'].items():
#                     setattr(store.hero, attr, value)
#             
#             # Restore character states
#             if 'chars' in state and hasattr(store, 'chars'):
#                 for saved_char in state['chars']:
#                     char_id = saved_char.get('id')
#                     if char_id:
#                         for char in store.chars:
#                             if hasattr(char, 'id') and char.id == char_id:
#                                 for attr, value in saved_char.items():
#                                     if attr != 'id' and hasattr(char, attr):
#                                         setattr(char, attr, value)
#             
#             # Restore DONE and DONE_HOUR
#             if hasattr(store, 'DONE'):
#                 store.DONE = state['DONE'].copy()
#             if hasattr(store, 'DONE_HOUR'):
#                 store.DONE_HOUR = state['DONE_HOUR'][:]
#             
#             # Update game state if needed
#             if hasattr(store.game, 'update_rooms'):
#                 game.update_rooms()
#                 
#             return True
#             
#         except Exception as e:
#             safe_notify(f"Error restoring game state: {str(e)}")
#             return False
# 
#     def play_nsfw_scene(label_name):
#         """Play an NSFW scene"""
#         try:
#             # Save current game state
#             original_state = save_game_state()
#             if not original_state:
#                 safe_notify("Failed to save game state")
#                 return False
#             
#             # Check and set only required conditions for a scene
#             if not check_scene_conditions(label_name):
#                 safe_notify("Failed to set required conditions")
#                 restore_game_state(original_state)  # Restore on failure
#                 return False
#             
#             # Set current scene
#             store._scene_state.current_scene = label_name
#             
#             try:
#                 # Call the scene
#                 renpy.call_in_new_context(label_name)
#                 safe_notify(f"Scene played successfully: {label_name}")
#                 return True
#                 
#             except Exception as e:
#                 safe_notify(f"Error playing scene: {str(e)}")
#                 return False
#                 
#             finally:
#                 # Always restore original state after scene
#                 restore_game_state(original_state)
#                 store._scene_state.current_scene = None
#             
#         except Exception as e:
#             debug_messages.append(f"Error playing scene: {str(e)}")
#             debug_messages.append(f"Error type: {str(e.__class__.__name__)}")
#             safe_notify(f"Error playing scene: {str(e)}")
#             return False
# 
#     def analyze_scene_label(label_name):
#         """Analyze scene label to determine required conditions"""
#         conditions = {'location': 'home', 'time': 20}  # Default conditions
#         
#         # Split label into parts
#         parts = label_name.lower().split('_')
#         if len(parts) < 2:
#             return conditions
#             
#         character = parts[0]
#         scene_type = parts[1:]  # Rest of the parts describe the scene
#         
#         # Location conditions
#         club_characters = {'audrey', 'harmony', 'lavish', 'sasha'}
#         if character in club_characters or 'club' in scene_type or 'dance' in scene_type:
#             conditions['location'] = 'club'
#             conditions['time'] = 23  # Club scenes happen late
#         
#         # Time conditions based on scene type
#         if 'morning' in scene_type:
#             conditions['time'] = 8
#         elif 'night' in scene_type:
#             conditions['time'] = 23
#         elif 'evening' in scene_type:
#             conditions['time'] = 20
#         
#         # Relationship requirements
#         relationship_level = 0
#         if 'sex' in scene_type or 'fuck' in scene_type:
#             relationship_level = 2
#         elif 'kiss' in scene_type or 'romance' in scene_type:
#             relationship_level = 1
#         elif 'marry' in scene_type or 'love' in scene_type:
#             relationship_level = 3
#         
#         if relationship_level > 0:
#             conditions['relationship'] = relationship_level
#         
#         # Event requirements
#         if 'after' in scene_type or 'continue' in scene_type or 'next' in scene_type:
#             # Find previous event that needs to be completed
#             prev_event = f"{character}_{'_'.join(scene_type[:-1])}"
#             conditions['event_done'] = [prev_event]
#         
#         # Money requirements for special scenes
#         if 'private' in scene_type or 'vip' in scene_type:
#             conditions['money'] = 500
#         elif 'special' in scene_type or 'premium' in scene_type:
#             conditions['money'] = 1000
#         
#         debug_messages.append(f"Analyzed conditions for {label_name}: {conditions}")
#         return conditions
# 
#     def get_scene_category(label_name):
#         """Get character name as primary category"""
#         parts = label_name.lower().split('_')
#         
#         # Multi-person scene patterns
#         harem_patterns = [
#             # Character combinations
#             'breelexi', 'breeminami', 'breesasha', 'leximinami', 'minamisam', 'samsasha',
#             'breeminamisamsasha', 'breeminamisasha', 'breesamsasha', 'leximinamisam',
#             'lexisamsasha', 'breeleximinamisamsasha',
#             
#             # Group keywords
#             'harem', 'group', 'orgy', 'gangbang', 'party',
#             
#             # Specific numbers
#             'sixsome', 'fivesome', 'foursome', 'threesome', '3some',
#             
#             # Generic multi
#             'bitches', 'girls', 'multiple', 'many', 'all', 'everyone'
#         ]
#         
#         # Check for harem/group scenes
#         if any(x in label_name.lower() for x in harem_patterns):
#             return "Harem"
#         elif parts and parts[0] in CHARACTER_RPAS:
#             return parts[0].title()
#         return "Other"
# 
#     def get_scene_subcategory(label_name):
#         """Get scene type as subcategory"""
#         label = label_name.lower()
#         parts = label.split('_')
#         
#         # Special Events
#         if any(x in label for x in ['xmas', 'christmas', 'halloween', 'birthday']):
#             return "Special Events"
#             
#         # Group Scenes - check these first
#         elif 'sixsome' in label or 'fivesome' in label:
#             return "Group 5+"
#         elif 'foursome' in label:
#             return "Group 4"
#         elif 'threesome' in label or '3some' in label:
#             return "Group 3"
#         elif any(x in label for x in ['breeminamisamsasha', 'breeminamisasha']):
#             return "Group 5+"
#         elif any(x in label for x in ['breesamsasha', 'leximinamisam', 'lexisamsasha']):
#             return "Group 4"
#         elif any(x in label for x in ['breelexi', 'breeminami', 'breesasha', 'leximinami', 'minamisam', 'samsasha']):
#             return "Group 3"
#         elif any(x in label for x in ['lesbian_sex', 'sandwich', 'girls_']):
#             return "Lesbian Group"
#         elif any(x in label for x in ['harem', 'group', 'orgy', 'gangbang', 'party']):
#             return "Group Other"
#             
#         # Location-based
#         elif any(x in label for x in ['club', 'office', 'shower', 'bath', 'bedroom', 'kitchen', 
#                                     'beach', 'pool', 'car', 'school', 'gym', 'hottub']):
#             return "Location"
#             
#         # Time-based
#         elif any(x in label for x in ['morning', 'night', 'evening']):
#             return "Time"
#             
#         # Romance/Story
#         elif any(x in label for x in ['date', 'meet', 'visit', 'hangout']):
#             return "Romance"
#         elif any(x in label for x in ['talk', 'story', 'event']):
#             return "Story"
#             
#         # Sexual Content
#         elif any(x in label for x in ['bj', 'oral', 'handjob', 'throat', 'lick']):
#             return "Oral"
#         elif any(x in label for x in ['strip', 'dance', 'show', 'tease']):
#             return "Performance"
#         elif any(x in label for x in ['mast', 'solo', 'self', 'finger']):
#             return "Solo"
#         elif any(x in label for x in ['sex', 'fuck', 'missionary', 'doggy', 'cowgirl']):
#             return "Sex"
#         else:
#             return "Other"
# 
#     def get_scene_requirements(label_name):
#         """Get requirements for a scene"""
#         requirements = {
#             'relationship': 0,
#             'corruption': 0,
#             'love': 0,
#             'sub': 0,
#             'previous_events': [],
#             'location': None,
#             'time': None,
#             'outfits': [],
#             'states': []
#         }
#         
#         # Check event definition for requirements
#         event_def, event_type = find_event_definition(label_name)
#         if event_def:
#             if hasattr(event_def, 'conditions'):
#                 for condition in event_def.conditions:
#                     if hasattr(condition, 'value'):
#                         if condition.stat == 'love':
#                             requirements['love'] = condition.value
#                         elif condition.stat == 'corruption':
#                             requirements['corruption'] = condition.value
#                         elif condition.stat == 'sub':
#                             requirements['sub'] = condition.value
#                         elif condition.stat == 'rel':
#                             requirements['relationship'] = condition.value
#                             
#             if hasattr(event_def, 'location'):
#                 requirements['location'] = event_def.location
#                 
#             if hasattr(event_def, 'time'):
#                 requirements['time'] = event_def.time
#                 
#         # Check label name for hints
#         label = label_name.lower()
#         if 'morning' in label:
#             requirements['time'] = 8
#         elif 'night' in label:
#             requirements['time'] = 23
#         elif 'evening' in label:
#             requirements['time'] = 20
#             
#         if 'club' in label:
#             requirements['location'] = 'club'
#         elif 'office' in label:
#             requirements['location'] = 'office'
#         elif 'shower' in label:
#             requirements['location'] = 'shower'
#             
#         return requirements
# 
#     def get_scene_description(label_name, requirements=None):
#         """Get a detailed scene description"""
#         if not requirements:
#             requirements = get_scene_requirements(label_name)
#             
#         # Create base description from label
#         parts = label_name.split('_')
#         description = " ".join(parts[1:]).title()
#         
#         # Add requirements if significant
#         req_text = []
#         if requirements['love'] > 0:
#             req_text.append(f"Love {requirements['love']}+")
#         if requirements['corruption'] > 0:
#             req_text.append(f"Corruption {requirements['corruption']}+")
#         if requirements['sub'] > 0:
#             req_text.append(f"Sub {requirements['sub']}+")
#         if requirements['relationship'] > 0:
#             req_text.append(f"Relationship {requirements['relationship']}+")
#         if requirements['location']:
#             req_text.append(f"At {requirements['location'].title()}")
#         if requirements['time']:
#             req_text.append(f"Time: {requirements['time']}:00")
#             
#         if req_text:
#             description += f" ({', '.join(req_text)})"
#             
#         return description
# 
#     def scan_for_nsfw_scenes():
#         """Scan game files for NSFW scenes"""
#         try:
#             global discovered_scenes, current_category
#             discovered_scenes = {}
#             
#             # Initialize categories for all characters and Harem
#             discovered_scenes = {char.title(): {} for char in CHARACTER_RPAS}
#             discovered_scenes["Harem"] = {}  # Add Harem category
#             
#             # Debug counter
#             total_scenes = 0
#             debug_messages.append("Starting scene scan...")
#             
#             # Get all available labels in the game
#             all_labels = list(renpy.game.script.namemap.items())
#             debug_messages.append(f"Found {len(all_labels)} total labels")
#             
#             for label_name, node in all_labels:
#                 if isinstance(label_name, str):
#                     try:
#                         # Only debug print for potential NSFW labels
#                         parts = label_name.lower().split('_')
#                         if parts and parts[0] in CHARACTER_RPAS:
#                             debug_messages.append(f"Checking potential NSFW label: {label_name}")
#                         
#                         if is_nsfw_label(label_name):
#                             category = get_scene_category(label_name)
#                             subcategory = get_scene_subcategory(label_name)
#                             requirements = get_scene_requirements(label_name)
#                             description = get_scene_description(label_name, requirements)
#                             
#                             # Initialize category if needed
#                             if category not in discovered_scenes:
#                                 discovered_scenes[category] = {}
#                                 debug_messages.append(f"Created new category: {category}")
#                                 
#                             if subcategory not in discovered_scenes[category]:
#                                 discovered_scenes[category][subcategory] = []
#                                 debug_messages.append(f"Created new subcategory for {category}: {subcategory}")
#                             
#                             # Add the scene
#                             discovered_scenes[category][subcategory].append({
#                                 "label": label_name,
#                                 "description": description,
#                                 "rpa_file": f"{category.lower()}.rpa",
#                                 "requirements": requirements
#                             })
#                             total_scenes += 1
#                             
#                             # Debug print for found scene
#                             debug_messages.append(f"Found scene: {category} - {subcategory} - {description}")
#                     except Exception as e:
#                         debug_messages.append(f"Error processing label {label_name}: {str(e)}")
#                         continue
#             
#             # Sort scenes within each subcategory
#             for category in discovered_scenes:
#                 for subcategory in discovered_scenes[category]:
#                     discovered_scenes[category][subcategory].sort(key=lambda x: x['description'])
#                     debug_messages.append(f"Sorted {len(discovered_scenes[category][subcategory])} scenes in {category}/{subcategory}")
#             
#             # Set initial category if none selected
#             if not current_category and discovered_scenes:
#                 current_category = list(discovered_scenes.keys())[0]
#                 debug_messages.append(f"Set initial category to: {current_category}")
#             
#             # Debug summary
#             debug_messages.append(f"Total scenes found: {total_scenes}")
#             for category in discovered_scenes:
#                 count = sum(len(scenes) for scenes in discovered_scenes[category].values())
#                 debug_messages.append(f"{category}: {count} scenes")
#                 
#             debug_messages.append("Scene scanning complete!")
#                 
#         except Exception as e:
#             debug_messages.append(f"Error scanning scenes: {str(e)}")
#             debug_messages.append(f"Error details: {str(e.__class__.__name__)}")
# 
#     def is_nsfw_label(label_name):
#         """Check if a label name is likely an NSFW scene"""
#         # First check if it starts with a character name or is a harem scene
#         parts = label_name.lower().split('_')
#         if not parts:
#             return False
#             
#         # Check for harem scenes
#         if any(x in parts for x in ['breelexi', 'breeminami', 'breesasha', 'leximinami', 'minamisam', 'samsasha']):
#             return True
#             
#         # Check for regular character scenes
#         if not parts[0] in CHARACTER_RPAS:
#             return False
#             
#         # Then check for NSFW content
#         nsfw_patterns = [
#             # Full Scenes
#             r'date', r'meet', r'visit', r'hangout', r'event',
#             
#             # Basic Actions
#             r'sex', r'fuck', r'bj', r'handjob', r'lick', r'suck',
#             r'mast', r'solo', r'self', r'finger',
#             r'tit', r'boob', r'breast', r'ass', r'anal', r'rim',
#             r'finger', r'fist', r'face', r'feet', r'foot',
#             
#             # Positions
#             r'missionary', r'doggy', r'cowgirl', r'reverse',
#             r'stand', r'spoon', r'69', r'lotus', r'scissor',
#             r'side', r'prone', r'chair', r'table', r'wall',
#             
#             # States/Actions
#             r'nude', r'naked', r'undress', r'strip', r'tease',
#             r'dance', r'show', r'play', r'rub', r'grind', r'hump',
#             r'cum', r'climax', r'orgasm', r'squirt', r'cream',
#             
#             # Locations
#             r'shower', r'bath', r'bed', r'couch', r'kitchen',
#             r'beach', r'pool', r'car', r'office', r'school',
#             r'church', r'gym', r'club', r'bar', r'room',
#             r'hotel', r'motel', r'house', r'apartment',
#             
#             # Group/Harem
#             r'threesome', r'3some', r'group', r'orgy', r'harem',
#             r'mmf', r'ffm', r'mff', r'fmf', r'mfm', r'fff',
#             r'gangbang', r'gang', r'swap', r'share', r'party',
#             r'multiple', r'many', r'all', r'everyone',
#             
#             # Specific Harem Actions
#             r'sixsome', r'fivesome', r'foursome', r'sandwich',
#             r'lesbian_sex', r'couch_fun', r'shower_threesome'
#         ]
#         
#         # Check if any pattern matches
#         for pattern in nsfw_patterns:
#             if pattern in label_name.lower():
#                 return True
#         return False
# 
#     def analyze_event_conditions(label_name):
#         """Analyze what conditions an event needs and return them"""
#         conditions = {
#             'hero': {},
#             'character': {},
#             'room': None,
#             'flags': [],
#             'stats': {},
#             'time': None,
#             'other': {}
#         }
#         
#         try:
#             # First find the actual event definition
#             event_def, event_type = find_event_definition(label_name)
#             
#             if event_def:
#                 safe_notify(f"Found {event_type} definition for {label_name}")
#                 
#                 # Get conditions list
#                 if hasattr(event_def, 'conditions'):
#                     for condition in event_def.conditions:
#                         # Handle HeroTarget conditions
#                         if isinstance(condition, HeroTarget):
#                             for subcond in condition.conditions:
#                                 if isinstance(subcond, IsGender):
#                                     conditions['hero']['gender'] = subcond.gender
#                                 elif isinstance(subcond, HasStamina):
#                                     conditions['hero']['stamina'] = True
#                                 elif isinstance(subcond, MinStat):
#                                     if 'stats' not in conditions['hero']:
#                                         conditions['hero']['stats'] = {}
#                                     conditions['hero']['stats'][subcond.stat] = subcond.value
#                                 elif isinstance(subcond, IsRoom):
#                                     conditions['room'] = subcond.room
#                                 elif isinstance(subcond, HasRoomTag):
#                                     conditions['room'] = subcond.tag
#                                     
#                         # Handle PersonTarget conditions
#                         elif isinstance(condition, PersonTarget):
#                             char = condition.person
#                             char_id = char.id if hasattr(char, 'id') else None
#                             if char_id:
#                                 conditions['character']['id'] = char_id
#                                 conditions['character']['flags'] = []
#                                 for subcond in condition.conditions:
#                                     if isinstance(subcond, IsActive):
#                                         conditions['character']['active'] = True
#                                     elif isinstance(subcond, OnDate):
#                                         conditions['character']['on_date'] = True
#                                     elif isinstance(subcond, MinStat):
#                                         if 'stats' not in conditions['character']:
#                                             conditions['character']['stats'] = {}
#                                         conditions['character']['stats'][subcond.stat] = subcond.value
#                                     elif isinstance(subcond, IsFlag):
#                                         conditions['character']['flags'].append(subcond.flag)
#                                     elif isinstance(subcond, IsGender):
#                                         conditions['character']['gender'] = subcond.gender
#                                     elif isinstance(subcond, IsLocation):
#                                         conditions['character']['location'] = subcond.location
#                                         
#                         # Handle IsDone conditions
#                         elif isinstance(condition, IsDone):
#                             conditions['flags'].append(condition.label)
#                             
#                 # Get other event properties
#                 if event_type == 'activity':
#                     if hasattr(event_def, 'once_day'):
#                         conditions['other']['once_day'] = event_def.once_day
#                     if hasattr(event_def, 'once_week'):
#                         conditions['other']['once_week'] = event_def.once_week
#                     if hasattr(event_def, 'duration'):
#                         conditions['other']['duration'] = event_def.duration
#                 elif event_type == 'event':
#                     if hasattr(event_def, 'do_once'):
#                         conditions['other']['do_once'] = event_def.do_once
#                     if hasattr(event_def, 'priority'):
#                         conditions['other']['priority'] = event_def.priority
#                 
#                 safe_notify(f"Found conditions: {conditions}")
#             else:
#                 safe_notify(f"No definition found for {label_name}, using label analysis")
#                 # Fallback to label analysis for room/time hints
#                 if "office" in label_name:
#                     conditions['room'] = "mcoffice"
#                 elif "club" in label_name:
#                     conditions['room'] = "club"
#                 elif "restaurant" in label_name:
#                     conditions['room'] = "date_restaurant"
#                 elif "hottub" in label_name:
#                     conditions['room'] = "hot_tub"
#                 elif "street" in label_name:
#                     conditions['room'] = "street"
#                 else:
#                     conditions['room'] = "bedroom1"
#                     
#                 if "night" in label_name:
#                     conditions['time'] = 23
#                 elif "evening" in label_name:
#                     conditions['time'] = 20
#                 elif "morning" in label_name:
#                     conditions['time'] = 8
#             
#         except Exception as e:
#             safe_notify(f"Error analyzing conditions: {str(e)}")
#             
#         return conditions
# 
#     def check_scene_conditions(label_name):
#         """Check and set only required conditions for a scene"""
#         try:
#             # Analyze what conditions are needed
#             required_conditions = analyze_event_conditions(label_name)
#             safe_notify(f"Analyzing conditions for: {label_name}")
#             
#             # Set only those specific conditions
#             if not set_specific_conditions(required_conditions):
#                 safe_notify("Failed to set required conditions")
#                 return False
#                 
#             safe_notify(f"Successfully set conditions for: {label_name}")
#             return True
#             
#         except Exception as e:
#             safe_notify(f"Error in check_scene_conditions: {str(e)}")
#             return False
# 
#     def find_event_definition(label_name):
#         """Find the actual event/activity definition from the store"""
#         try:
#             # Search in all store variables
#             for var_name, value in store.__dict__.items():
#                 # Check InteractActivity definitions
#                 if isinstance(value, dict) and label_name in value:
#                     event_def = value[label_name]
#                     if hasattr(event_def, 'conditions'):
#                         return event_def, 'activity'
#                         
#             # Also check Event definitions in case it's an Event
#             if hasattr(store, 'all_events'):
#                 for event in store.all_events:
#                     if event.label == label_name:
#                         return event, 'event'
#                         
#             return None, None
#             
#         except Exception as e:
#             safe_notify(f"Error finding event definition: {str(e)}")
#             return None, None
# 
#     def set_specific_conditions(conditions):
#         """Set only the conditions needed for this event"""
#         try:
#             # Essential game state setup
#             if not hasattr(store, 'game'):
#                 store.game = Game()
#             if not hasattr(store.game, 'calendar'):
#                 store.game.calendar = GameCalendar(store.game)
#             if not hasattr(store, 'hero'):
#                 store.hero = object()
#             if not hasattr(store, 'DONE'):
#                 store.DONE = {}
#             
#             # Essential hero setup (minimum needed)
#             store.hero.activity = None
#             if not hasattr(store.hero, 'stamina'):
#                 store.hero.stamina = 100
#             
#             # Set hero conditions
#             if conditions['hero']:
#                 if 'gender' in conditions['hero']:
#                     store.hero.gender = conditions['hero']['gender']
#                 else:
#                     # Default to male if not specified
#                     store.hero.gender = "male"
#                     
#                 if 'stamina' in conditions['hero']:
#                     store.hero.stamina = 999
#                     
#                 if 'stats' in conditions['hero']:
#                     for stat, value in conditions['hero']['stats'].items():
#                         current = getattr(store.hero, stat, 0)
#                         if current < value + 10:
#                             setattr(store.hero, stat, value + 10)  # Add buffer
#                             
#             # Set character conditions
#             if conditions['character']:
#                 char_id = conditions['character'].get('id')
#                 if char_id and hasattr(store, 'chars'):
#                     # First ensure all characters exist and have basic properties
#                     for char in store.chars:
#                         if hasattr(char, 'id'):
#                             # Set basic properties for all characters
#                             if hasattr(char, 'is_active'):
#                                 char.is_active = True
#                             if hasattr(char, 'gender'):
#                                 char.gender = "male"  # Default gender
#                             if hasattr(char, 'location'):
#                                 char.location = conditions.get('room', 'street')  # Use event room or default
#                             
#                             # Set minimum stats for all characters
#                             for stat in ['love', 'sub', 'corruption', 'rel']:
#                                 if hasattr(char, stat):
#                                     current = getattr(char, stat, 0)
#                                     if current < 60:  # Minimum threshold
#                                         setattr(char, stat, 60)
#                     
#                     # Then set specific character conditions
#                     for char in store.chars:
#                         if hasattr(char, 'id') and char.id == char_id:
#                             # Essential character setup
#                             if hasattr(char, 'is_active'):
#                                 char.is_active = True
#                             if hasattr(char, 'on_date'):
#                                 char.on_date = True
#                             if hasattr(char, 'location'):
#                                 char.location = conditions.get('room', 'street')
#                             
#                             # Set required stats
#                             if 'stats' in conditions['character']:
#                                 for stat, value in conditions['character']['stats'].items():
#                                     current = getattr(char, stat, 0)
#                                     if current < value + 10:
#                                         setattr(char, stat, value + 10)
#                             
#                             # Set character flags
#                             if 'flags' in conditions['character']:
#                                 for flag in conditions['character']['flags']:
#                                     flag_name = f"{char.id}_{flag}"
#                                     store.DONE[flag_name] = True
#                             
#             # Set room
#             if conditions['room']:
#                 store.game.room = conditions['room']
#                 if hasattr(store.game, 'rooms'):
#                     for room in store.game.rooms:
#                         if hasattr(room, 'tag') and room.tag == conditions['room']:
#                             room.available = True
#                             room.unlocked = True
#                             room.discovered = True
#             else:
#                 # Default to street if no room specified (since many events need this)
#                 store.game.room = "street"
#                 
#             # Set flags
#             if conditions['flags']:
#                 for flag in conditions['flags']:
#                     store.DONE[flag] = True
#                     
#             # Essential time setup
#             store.DONE_HOUR = []  # Clear time restrictions
#             if conditions['time']:
#                 store.game.hour = conditions['time']
#             else:
#                 store.game.hour = 20  # Default to evening
#                 
#             # Handle other properties
#             if conditions['other']:
#                 if conditions['other'].get('once_day'):
#                     store.DONE_HOUR = []
#                 if conditions['other'].get('once_week'):
#                     store.game.week_day = 1
#                     
#             # Essential game state (minimum needed)
#             store.game.season = 0
#             store.game.day = 1
#             store.game.week_day = 1
#             store.game.days_played = 0
#             
#             # Update game state if needed
#             if hasattr(store.game, 'update_rooms'):
#                 game.update_rooms()
#                 
#             return True
#             
#         except Exception as e:
#             safe_notify(f"Error setting conditions: {str(e)}")
#             return False
# 
# # Labels for scene setup and playback
# label setup_nsfw_game:
#     python:
#         try:
#             debug_messages.append("Setting up NSFW game...")
#             
#             # Initialize game if needed
#             if not hasattr(store, 'game'):
#                 store.game = Game()
#                 store.game.calendar = GameCalendar(store.game)
#                 debug_messages.append("Game initialized")
#             
#             # Initialize or restore state
#             if store._scene_state.previous_state:
#                 restore_game_state(store._scene_state.previous_state)
#                 debug_messages.append("Previous state restored")
#             else:
#                 store.DONE = {}
#                 store.DONE_HOUR = []
#                 store.game.hour = 8
#                 store.game.season = 0  # Spring
#                 store.game.day = 1
#                 store.game.week_day = 1
#                 store.game.days_played = 0
#                 store.HIDE_UI = False
#                 debug_messages.append("New game state initialized")
#             
#             # Initialize required variables
#             store.p = "s"  # Default player state
#             if not hasattr(store, 'achievement'):
#                 store.achievement = object()
#             if not hasattr(store, 'hero'):
#                 store.hero = object()
#                 hero.activity = None
#             debug_messages.append("Game variables initialized")
#             
#             # Update rooms
#             game.update_rooms()
#             debug_messages.append("Rooms updated")
#             
#         except Exception as e:
#             debug_messages.append(f"Error in setup: {str(e)}")
#             debug_messages.append(f"Error type: {str(e.__class__.__name__)}")
#     
#     return
# 
# label cleanup_nsfw_game:
#     python:
#         try:
#             debug_messages.append("Cleaning up NSFW game...")
#             
#             # Restore previous state
#             restore_game_state(store._scene_state.previous_state)
#             debug_messages.append("Game state restored")
#             
#             # Clear current scene
#             store._scene_state.current_scene = None
#             debug_messages.append("Current scene cleared")
#             
#             # Show UI
#             store.HIDE_UI = False
#             debug_messages.append("UI shown")
#             
#             # Update game state
#             game.update_rooms()
#             if hasattr(store, 'hero'):
#                 hero.activity = None
#             debug_messages.append("Game state updated")
#             
#         except Exception as e:
#             debug_messages.append(f"Error in cleanup: {str(e)}")
#             debug_messages.append(f"Error type: {str(e.__class__.__name__)}")
#     
#     return
# 
# # Screen definition
# screen nsfw_selector():
#     modal True
#     zorder 200  # Ensure it's above other screens
#     
#     default show_debug = False
#     
#     # Background
#     add "gui/overlay/confirm.png"
#     
#     # Main frame
#     frame:
#         style_prefix "nsfw"
#         xfill True
#         yfill True
#         
#         has vbox:
#             spacing 20
#             
#         # Header with close button
#         hbox:
#             spacing 20
#             xfill True
#             
#             text "Scene Selector" style "nsfw_header_text"
#             
#             textbutton "Close":
#                 action Hide("nsfw_selector")
#                 style "nsfw_button"
#                 xalign 1.0
#         
#         # Main content area - split into columns
#         hbox:
#             spacing 20
#             
#             # Left column - Character selection
#             frame:
#                 style "nsfw_frame"
#                 xsize 300
#                 yfill True
#                 
#                 vbox:
#                     spacing 10
#                     xfill True
#                     
#                     text "Select Character:" style "nsfw_header_text"
#                     
#                     viewport:
#                         mousewheel True
#                         scrollbars "vertical"
#                         yfill True
#                         
#                         vbox:
#                             spacing 5
#                             for category in sorted(discovered_scenes.keys()):
#                                 textbutton category:
#                                     action [
#                                         SetVariable("current_category", category),
#                                         Function(lambda c=category: safe_notify(f"Selected {c}'s scenes")),
#                                         Function(lambda c=category: debug_messages.append(f"Displaying scenes for {c}")),
#                                         renpy.restart_interaction
#                                     ]
#                                     selected current_category == category
#                                     style "nsfw_button"
#                                     xfill True
#                 
#             # Right column - Scene selection
#             frame:
#                 style "nsfw_frame"
#                 xfill True
#                 yfill True
#                 
#                 vbox:
#                     spacing 15
#                     
#                     if current_category in discovered_scenes:
#                         viewport:
#                             mousewheel True
#                             scrollbars "vertical"
#                             yfill True
#                             
#                             vbox:
#                                 spacing 15
#                                 for subcategory in sorted(discovered_scenes[current_category].keys()):
#                                     vbox:
#                                         spacing 5
#                                         text "[ " + str(subcategory) + " ]" style "nsfw_category_text" substitute False
#                                         
#                                         for scene in discovered_scenes[current_category][subcategory]:
#                                             vbox:
#                                                 spacing 2
#                                                 textbutton scene["description"]:
#                                                     action [
#                                                         Function(lambda l=scene["label"]: debug_messages.append(f"Playing scene: {l}")),
#                                                         Function(play_nsfw_scene, scene["label"])
#                                                     ]
#                                                     hovered Function(lambda d=scene["description"]: safe_notify(f"Click to play: {d}"))
#                                                     style "nsfw_scene_button"
#                                                     xfill True
#                                                 
#                                                 if "requirements" in scene:
#                                                     $ reqs = scene["requirements"]
#                                                     $ req_text = []
#                                                     if reqs["love"] > 0:
#                                                         $ req_text.append(f"Love {reqs['love']}+")
#                                                     if reqs["corruption"] > 0:
#                                                         $ req_text.append(f"Corruption {reqs['corruption']}+")
#                                                     if reqs["sub"] > 0:
#                                                         $ req_text.append(f"Sub {reqs['sub']}+")
#                                                     if reqs["relationship"] > 0:
#                                                         $ req_text.append(f"Relationship {reqs['relationship']}+")
#                                                     if reqs["location"]:
#                                                         $ req_text.append(f"At {reqs['location'].title()}")
#                                                     if reqs["time"]:
#                                                         $ req_text.append(f"Time: {reqs['time']}:00")
#                                                     
#                                                     if req_text:
#                                                         text "Requirements: " + ", ".join(req_text) size 14 color "#888"
#                     else:
#                         text "â† Select a character to view their scenes" color "#fff" xalign 0.5 yalign 0.5
#                                                         
#         # Debug section at bottom
#         if show_debug:
#             frame:
#                 style "nsfw_frame"
#                 ysize 100
#                 
#                 viewport:
#                     mousewheel True
#                     scrollbars "vertical"
#                     
#                     vbox:
#                         spacing 5
#                         text f"Current Category: {current_category}" color "#fff"
#                         text f"Total Categories: {len(discovered_scenes)}" color "#fff"
#                         text f"Total Scenes: {sum(sum(len(scenes) for scenes in cat.values()) for cat in discovered_scenes.values())}" color "#fff"
#                         if current_category in discovered_scenes:
#                             text f"Scenes in {current_category}: {sum(len(scenes) for scenes in discovered_scenes[current_category].values())}" color "#fff"
#                             text f"Subcategories: {', '.join(discovered_scenes[current_category].keys())}" color "#fff"
#                         
#                         # Show debug messages
#                         for msg in debug_messages[-10:]:  # Show last 10 messages
#                             text msg color "#fff" size 16
# 
# # Style definitions
# style nsfw_frame:
#     background Frame("gui/button/choice_idle_background.png", gui.choice_button_borders)
#     padding (20, 20, 20, 20)
# 
# style nsfw_button:
#     size_group "nsfw"
#     idle_background Frame("gui/button/choice_idle_background.png", gui.choice_button_borders)
#     hover_background Frame("gui/button/choice_hover_background.png", gui.choice_button_borders)
#     selected_background Frame("gui/button/choice_hover_background.png", gui.choice_button_borders)
#     xminimum 200
#     yminimum 40
# 
# style nsfw_scene_button:
#     take nsfw_button
#     idle_background Frame("gui/button/choice_idle_background.png", gui.choice_button_borders, 5, 5)
#     hover_background Frame("gui/button/choice_hover_background.png", gui.choice_button_borders, 5, 5)
#     padding (10, 5, 10, 5)
#     yminimum 30
# 
# style nsfw_button_text:
#     idle_color "#fff"
#     hover_color "#ff69b4"
#     selected_color "#ff69b4"
#     size 20
#     xalign 0.5
#     yalign 0.5
# 
# style nsfw_scene_button_text:
#     take nsfw_button_text
#     size 18
# 
# style nsfw_category_text:
#     color "#ff69b4"
#     size 24
#     xalign 0.5
#     padding (0, 10, 0, 5)
# 
# style nsfw_header_text:
#     color "#ff69b4"
#     size 24
#     xalign 0.5
#     padding (0, 0, 0, 10)
# 
# # Key binding
# init python:
#     config.keymap['nsfw_selector'] = ['K_F9']
#     config.underlay.append(renpy.Keymap(nsfw_selector=lambda: renpy.show_screen('nsfw_selector')))
# 
# # Run initial scan
# init 1 python:
#     scan_for_nsfw_scenes()
#     debug_messages.append("Scene scanning complete")
#  It won't mess up your saves, but it's still smart to back them up just in case. Since this is my first mod, please be understanding if something doesn't work perfectly!
# To use this, just download and past it in game folder and then press F9 to open mod
#  Attachments event_selector.rpy 47 KB Views: 0 Last edited: Nov 28, 2024 Like Thinking Face Reactions: Gustarchelo, LewdHat, kamu002 and 3 others
