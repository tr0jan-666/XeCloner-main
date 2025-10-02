# Dev - CleanX - TchicoX
# Xiters Engine 1 - https://discord.gg/ePZ4E8sW5g
# Xiters Engine 2 - https://discord.gg/Wm5EsejGfd

import discord
import asyncio
import os
import sys
from discord.ext import commands
from colorama import init, Fore, Style
import aiohttp
import base64
from datetime import datetime

init(autoreset=True)

class DiscordCloneTool:
    def __init__(self):
        self.token = None
        self.token_type = None
        
    def print_banner(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print(Fore.BLUE + """
        ██████╗ ██╗███████╗ ██████╗ ██████╗ ██████╗ ██████╗ 
        ██╔══██╗██║██╔════╝██╔════╝██╔═══██╗██╔══██╗██╔══██╗
        ██║  ██║██║███████╗██║     ██║   ██║██████╔╝██║  ██║
        ██║  ██║██║╚════██║██║     ██║   ██║██╔══██╗██║  ██║
        ██████╔╝██║███████║╚██████╗╚██████╔╝██║  ██║██████╔╝
        ╚═════╝ ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝ 
        """ + Fore.CYAN + Style.BRIGHT + "         Server Cloning Framework" + Fore.WHITE + " v2.5\n")
        
        print(Fore.WHITE + "        ┌─[" + Fore.RED + "Powered by CleanX" + Fore.WHITE + "]")
        print(Fore.WHITE + "        └──> " + Fore.LIGHTBLACK_EX + "https://discord.gg/ePZ4E8sW5g\n")
        
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(Fore.LIGHTBLACK_EX + f"        [{current_time}] " + Fore.GREEN + "[READY] " + Fore.WHITE + "System initialized")
        print()
    
    def show_menu(self):
        print(Fore.RED + "┌──(" + Fore.LIGHTBLUE_EX + Style.BRIGHT + "user" + Fore.RED + "@" + Fore.LIGHTBLUE_EX + "discord-cloner" + Fore.RED + ")-[" + Fore.WHITE + "~" + Fore.RED + "]")
        print(Fore.RED + "└─" + Fore.LIGHTBLUE_EX + "# " + Fore.WHITE + "Main Menu" + Fore.LIGHTBLACK_EX + " - Select operation:")
        print()
        print(Fore.WHITE + "    ╔═══════════════════════════════════════════════════╗")
        print(Fore.WHITE + "    ║  " + Fore.LIGHTBLACK_EX + "ID  " + Fore.WHITE + "│ " + Fore.YELLOW + "COMMAND     " + Fore.WHITE + "│ " + Fore.CYAN + "DESCRIPTION                  " + Fore.WHITE + "║")
        print(Fore.WHITE + "    ╠═══════════════════════════════════════════════════╣")
        print(Fore.WHITE + "    ║  " + Fore.GREEN + "[1]" + Fore.WHITE + " │ " + Fore.YELLOW + "Clone       " + Fore.WHITE + "│ " + Fore.LIGHTBLACK_EX + "Execute server cloning       " + Fore.WHITE + "║")
        print(Fore.WHITE + "    ║  " + Fore.GREEN + "[2]" + Fore.WHITE + " │ " + Fore.YELLOW + "Backup      " + Fore.WHITE + "│ " + Fore.LIGHTBLACK_EX + "Create server backup         " + Fore.WHITE + "║")
        print(Fore.WHITE + "    ║  " + Fore.GREEN + "[3]" + Fore.WHITE + " │ " + Fore.YELLOW + "Info        " + Fore.WHITE + "│ " + Fore.LIGHTBLACK_EX + "Display server information   " + Fore.WHITE + "║")
        print(Fore.WHITE + "    ║  " + Fore.RED + "[0]" + Fore.WHITE + " │ " + Fore.YELLOW + "Exit        " + Fore.WHITE + "│ " + Fore.LIGHTBLACK_EX + "Terminate session            " + Fore.WHITE + "║")
        print(Fore.WHITE + "    ╚═══════════════════════════════════════════════════╝")
        print()
    
    def log(self, msg, level="INFO"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        colors = {
            "INFO": (Fore.CYAN, "•"),
            "SUCCESS": (Fore.GREEN, "✓"),
            "ERROR": (Fore.RED, "✗"),
            "WARNING": (Fore.YELLOW, "⚠"),
            "LOADING": (Fore.MAGENTA, "~"),
            "CLONE": (Fore.RED, "⚔")
        }
        col, ico = colors.get(level, (Fore.WHITE, "•"))
        print(f"{Fore.LIGHTBLACK_EX}[{timestamp}] {col}[{ico}] {Fore.WHITE}{msg}")
    
    def section(self, title):
        print()
        print(Fore.BLUE + "═" * 70)
        print(Fore.BLUE + "║ " + Fore.WHITE + Style.BRIGHT + title)
        print(Fore.BLUE + "═" * 70)
    
    def subsection(self, title):
        print()
        print(Fore.LIGHTBLACK_EX + "─" * 70)
        print(Fore.CYAN + "├─ " + Fore.WHITE + title)
        print(Fore.LIGHTBLACK_EX + "─" * 70)
    
    def prompt(self, text, required=True):
        prompt_text = Fore.RED + "┌──(" + Fore.LIGHTBLUE_EX + Style.BRIGHT + "user" + Fore.RED + "@" + Fore.LIGHTBLUE_EX + "discord-cloner" + Fore.RED + ")-[" + Fore.WHITE + "~" + Fore.RED + "]\n└─" + Fore.LIGHTBLUE_EX + "# "
        
        if required:
            return input(prompt_text + Fore.YELLOW + text + Fore.WHITE + ": ")
        else:
            return input(prompt_text + Fore.LIGHTBLACK_EX + text + Fore.WHITE + ": ")
    
    async def verify_token(self, token):
        self.log("Initiating authentication protocol...", "LOADING")
        
        if token.startswith('Bot '):
            return await self.verify_bot_token(token)
        else:
            return await self.verify_user_token(token)
    
    async def verify_bot_token(self, token):
        try:
            intents = discord.Intents.all()
            bot = commands.Bot(command_prefix='!', intents=intents)
            
            @bot.event
            async def on_ready():
                self.log(f"Bot authenticated → {bot.user.name}#{bot.user.discriminator}", "SUCCESS")
                self.log(f"Bot ID: {bot.user.id}", "INFO")
                self.token_type = "bot"
                await bot.close()
            
            await bot.start(token)
            self.token = token
            return True
        except discord.LoginFailure:
            self.log("Authentication failed: Invalid bot token", "ERROR")
            return False
        except Exception as e:
            self.log(f"Authentication error: {str(e)}", "ERROR")
            return False
    
    async def verify_user_token(self, token):
        try:
            headers = {'Authorization': token, 'Content-Type': 'application/json'}
            
            async with aiohttp.ClientSession() as session:
                async with session.get('https://discord.com/api/v9/users/@me', headers=headers) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        disc = data['discriminator'] if data['discriminator'] != '0' else ''
                        username = f"{data['username']}#{disc}" if disc else data['username']
                        self.log(f"User authenticated → {username}", "SUCCESS")
                        self.log(f"User ID: {data['id']}", "INFO")
                        self.token = token
                        self.token_type = "user"
                        return True
                    else:
                        self.log("Authentication failed: Invalid user token", "ERROR")
                        return False
        except Exception as e:
            self.log(f"Authentication error: {str(e)}", "ERROR")
            return False
    
    async def api_call(self, method, endpoint, data=None):
        headers = {'Authorization': self.token, 'Content-Type': 'application/json'}
        url = f"https://discord.com/api/v9{endpoint}"
        
        async with aiohttp.ClientSession() as session:
            async with session.request(method, url, headers=headers, json=data) as resp:
                if resp.status in [200, 201, 204]:
                    if resp.content_type == 'application/json':
                        return await resp.json()
                    return True
                return None
    
    def progress_bar(self, current, total, prefix='', suffix=''):
        bar_length = 40
        filled = int(bar_length * current // total)
        bar = '█' * filled + '░' * (bar_length - filled)
        percent = int(100 * current / total)
        
        print(f'\r{Fore.LIGHTBLACK_EX}[{Fore.GREEN}{bar}{Fore.LIGHTBLACK_EX}] {Fore.CYAN}{percent}%{Fore.WHITE} {prefix} {suffix}', end='')
        if current == total:
            print()
    
    async def clone_user(self, src_id, tgt_id):
        try:
            self.section("CLONE INITIATED")
            self.log("Launching clone operation...", "CLONE")
            
            src = await self.api_call('GET', f'/guilds/{src_id}')
            tgt = await self.api_call('GET', f'/guilds/{tgt_id}')
            
            if not src or not tgt:
                self.log("Target acquisition failed: Cannot access servers", "ERROR")
                return
            
            self.subsection("TARGET LOCKED")
            print(Fore.LIGHTBLACK_EX + "    Source Server " + Fore.WHITE + "│ " + Fore.CYAN + f"{src['name']}")
            print(Fore.LIGHTBLACK_EX + "    Target Server " + Fore.WHITE + "│ " + Fore.YELLOW + f"{tgt['name']}")
            print(Fore.LIGHTBLACK_EX + "    Members       " + Fore.WHITE + "│ " + Fore.GREEN + f"{src.get('approximate_member_count', 'N/A')}")
            
            self.subsection("PHASE 1: PURGING TARGET")
            
            channels = await self.api_call('GET', f'/guilds/{tgt_id}/channels')
            if channels:
                self.log(f"Deleting {len(channels)} channels...", "LOADING")
                for i, ch in enumerate(channels):
                    await self.api_call('DELETE', f'/channels/{ch["id"]}')
                    self.progress_bar(i + 1, len(channels), 'Channels', f'│ {ch["name"][:30]}')
                    await asyncio.sleep(0.5)
            
            roles = await self.api_call('GET', f'/guilds/{tgt_id}/roles')
            if roles:
                deletable = [r for r in roles if r['name'] != "@everyone" and not r.get('managed', False)]
                self.log(f"Deleting {len(deletable)} roles...", "LOADING")
                for i, role in enumerate(deletable):
                    await self.api_call('DELETE', f'/guilds/{tgt_id}/roles/{role["id"]}')
                    self.progress_bar(i + 1, len(deletable), 'Roles', f'│ {role["name"][:30]}')
                    await asyncio.sleep(0.3)
            
            self.subsection("PHASE 2: CLONING ROLES")
            
            src_roles = await self.api_call('GET', f'/guilds/{src_id}/roles')
            if src_roles:
                role_map = {}
                sorted_roles = sorted([r for r in src_roles if r['name'] != "@everyone"], key=lambda x: x['position'])
                
                self.log(f"Creating {len(sorted_roles)} roles...", "LOADING")
                for i, role in enumerate(sorted_roles):
                    r_data = {
                        'name': role['name'],
                        'color': role['color'],
                        'hoist': role['hoist'],
                        'mentionable': role['mentionable'],
                        'permissions': str(role['permissions'])
                    }
                    new_role = await self.api_call('POST', f'/guilds/{tgt_id}/roles', r_data)
                    if new_role:
                        role_map[role['id']] = new_role['id']
                        self.progress_bar(i + 1, len(sorted_roles), 'Roles', f'│ {role["name"][:30]}')
                    await asyncio.sleep(0.3)
            
            self.subsection("PHASE 3: CLONING STRUCTURE")
            
            src_channels = await self.api_call('GET', f'/guilds/{src_id}/channels')
            if src_channels:
                cat_map = {}
                
                categories = sorted([ch for ch in src_channels if ch['type'] == 4], key=lambda x: x.get('position', 0))
                self.log(f"Creating {len(categories)} categories...", "LOADING")
                
                for i, cat in enumerate(categories):
                    perms = []
                    if 'permission_overwrites' in cat:
                        for ow in cat['permission_overwrites']:
                            if ow['type'] == 0 and ow['id'] in role_map:
                                perms.append({
                                    'id': role_map[ow['id']],
                                    'type': ow['type'],
                                    'allow': ow['allow'],
                                    'deny': ow['deny']
                                })
                            elif ow['type'] == 1:
                                perms.append(ow)
                    
                    cat_data = {
                        'name': cat['name'],
                        'type': 4,
                        'position': cat.get('position', 0),
                        'permission_overwrites': perms
                    }
                    
                    new_cat = await self.api_call('POST', f'/guilds/{tgt_id}/channels', cat_data)
                    if new_cat:
                        cat_map[cat['id']] = new_cat['id']
                        self.progress_bar(i + 1, len(categories), 'Categories', f'│ {cat["name"][:30]}')
                    await asyncio.sleep(0.3)
                
                channels = sorted([ch for ch in src_channels if ch['type'] in [0, 2, 5, 13, 15]], key=lambda x: (x.get('parent_id') or '', x.get('position', 0)))
                self.log(f"Creating {len(channels)} channels...", "LOADING")
                
                for i, ch in enumerate(channels):
                    perms = []
                    if 'permission_overwrites' in ch:
                        for ow in ch['permission_overwrites']:
                            if ow['type'] == 0 and ow['id'] in role_map:
                                perms.append({
                                    'id': role_map[ow['id']],
                                    'type': ow['type'],
                                    'allow': ow['allow'],
                                    'deny': ow['deny']
                                })
                            elif ow['type'] == 1:
                                perms.append(ow)
                    
                    ch_data = {
                        'name': ch['name'],
                        'type': ch['type'],
                        'position': ch.get('position', 0),
                        'permission_overwrites': perms
                    }
                    
                    if ch.get('parent_id') and ch['parent_id'] in cat_map:
                        ch_data['parent_id'] = cat_map[ch['parent_id']]
                    
                    if ch['type'] == 0:
                        if ch.get('topic'):
                            ch_data['topic'] = ch['topic']
                        if ch.get('rate_limit_per_user'):
                            ch_data['rate_limit_per_user'] = ch['rate_limit_per_user']
                        if ch.get('nsfw'):
                            ch_data['nsfw'] = ch['nsfw']
                    elif ch['type'] in [2, 13]:
                        if ch.get('bitrate'):
                            ch_data['bitrate'] = ch['bitrate']
                        if ch.get('user_limit'):
                            ch_data['user_limit'] = ch['user_limit']
                    
                    new_ch = await self.api_call('POST', f'/guilds/{tgt_id}/channels', ch_data)
                    if new_ch:
                        self.progress_bar(i + 1, len(channels), 'Channels', f'│ {ch["name"][:30]}')
                    await asyncio.sleep(0.3)
            
            self.subsection("PHASE 4: FINALIZING")
            
            self.log("Updating server metadata...", "LOADING")
            if src.get('name'):
                await self.api_call('PATCH', f'/guilds/{tgt_id}', {'name': src['name']})
                self.log(f"Server name updated → {src['name']}", "SUCCESS")
            
            if src.get('icon'):
                try:
                    icon_url = f"https://cdn.discordapp.com/icons/{src_id}/{src['icon']}.png"
                    async with aiohttp.ClientSession() as session:
                        async with session.get(icon_url) as resp:
                            if resp.status == 200:
                                icon_bytes = await resp.read()
                                icon_b64 = base64.b64encode(icon_bytes).decode('utf-8')
                                await self.api_call('PATCH', f'/guilds/{tgt_id}', {'icon': f'data:image/png;base64,{icon_b64}'})
                                self.log("Server icon updated", "SUCCESS")
                except:
                    pass
            
            self.section("Clone COMPLETED")
            print(Fore.GREEN + Style.BRIGHT + "    ✓ Clone operation successful")
            print(Fore.LIGHTBLACK_EX + "    Source: " + Fore.CYAN + src['name'])
            print(Fore.LIGHTBLACK_EX + "    Target: " + Fore.YELLOW + tgt['name'])
            print(Fore.LIGHTBLACK_EX + "    Status: " + Fore.GREEN + "COMPROMISED")
            
        except Exception as e:
            self.log(f"Clone failed: {str(e)}", "ERROR")
    
    async def clone_bot(self, src_id, tgt_id):
        try:
            intents = discord.Intents.all()
            bot = commands.Bot(command_prefix='!', intents=intents)
            
            @bot.event
            async def on_ready():
                src = bot.get_guild(int(src_id))
                tgt = bot.get_guild(int(tgt_id))
                
                if not src or not tgt:
                    self.log("Target acquisition failed", "ERROR")
                    await bot.close()
                    return
                
                self.section("Clone INITIATED")
                self.log("Launching clone operation...", "Clone")
                
                self.subsection("TARGET LOCKED")
                print(Fore.LIGHTBLACK_EX + "    Source Server " + Fore.WHITE + "│ " + Fore.CYAN + f"{src.name}")
                print(Fore.LIGHTBLACK_EX + "    Target Server " + Fore.WHITE + "│ " + Fore.YELLOW + f"{tgt.name}")
                print(Fore.LIGHTBLACK_EX + "    Members       " + Fore.WHITE + "│ " + Fore.GREEN + f"{src.member_count}")
                
                self.subsection("PHASE 1: PURGING TARGET")
                
                self.log(f"Deleting {len(tgt.channels)} channels...", "LOADING")
                for i, ch in enumerate(tgt.channels):
                    try:
                        await ch.delete()
                        self.progress_bar(i + 1, len(tgt.channels), 'Channels', f'│ {ch.name[:30]}')
                        await asyncio.sleep(0.5)
                    except:
                        pass
                
                deletable = [r for r in tgt.roles if r.name != "@everyone" and not r.managed]
                self.log(f"Deleting {len(deletable)} roles...", "LOADING")
                for i, role in enumerate(deletable):
                    try:
                        await role.delete()
                        self.progress_bar(i + 1, len(deletable), 'Roles', f'│ {role.name[:30]}')
                        await asyncio.sleep(0.3)
                    except:
                        pass
                
                self.subsection("PHASE 2: CLONING ROLES")
                
                role_map = {}
                sorted_roles = sorted([r for r in src.roles if r.name != "@everyone"], key=lambda x: x.position)
                
                self.log(f"Creating {len(sorted_roles)} roles...", "LOADING")
                for i, role in enumerate(sorted_roles):
                    try:
                        new_role = await tgt.create_role(
                            name=role.name,
                            color=role.color,
                            hoist=role.hoist,
                            mentionable=role.mentionable,
                            permissions=role.permissions
                        )
                        role_map[role.id] = new_role
                        self.progress_bar(i + 1, len(sorted_roles), 'Roles', f'│ {role.name[:30]}')
                        await asyncio.sleep(0.3)
                    except:
                        pass
                
                self.subsection("PHASE 3: CLONING STRUCTURE")
                
                cat_map = {}
                sorted_cats = sorted(src.categories, key=lambda x: x.position)
                
                self.log(f"Creating {len(sorted_cats)} categories...", "LOADING")
                for i, cat in enumerate(sorted_cats):
                    try:
                        ow = {}
                        for tgt_obj, overwrite in cat.overwrites.items():
                            if isinstance(tgt_obj, discord.Role):
                                if tgt_obj.id in role_map:
                                    ow[role_map[tgt_obj.id]] = overwrite
                            else:
                                ow[tgt_obj] = overwrite
                        
                        new_cat = await tgt.create_category(
                            name=cat.name,
                            overwrites=ow,
                            position=cat.position
                        )
                        cat_map[cat.id] = new_cat
                        self.progress_bar(i + 1, len(sorted_cats), 'Categories', f'│ {cat.name[:30]}')
                        await asyncio.sleep(0.3)
                    except:
                        pass
                
                all_chs = sorted([ch for ch in src.channels if not isinstance(ch, discord.CategoryChannel)], key=lambda x: (x.category.position if x.category else -1, x.position))
                
                self.log(f"Creating {len(all_chs)} channels...", "LOADING")
                for i, ch in enumerate(all_chs):
                    try:
                        ow = {}
                        for tgt_obj, overwrite in ch.overwrites.items():
                            if isinstance(tgt_obj, discord.Role):
                                if tgt_obj.id in role_map:
                                    ow[role_map[tgt_obj.id]] = overwrite
                            else:
                                ow[tgt_obj] = overwrite
                        
                        cat = None
                        if ch.category_id and ch.category_id in cat_map:
                            cat = cat_map[ch.category_id]
                        
                        if isinstance(ch, discord.TextChannel):
                            await tgt.create_text_channel(
                                name=ch.name,
                                category=cat,
                                overwrites=ow,
                                position=ch.position,
                                topic=ch.topic,
                                slowmode_delay=ch.slowmode_delay,
                                nsfw=ch.nsfw
                            )
                        elif isinstance(ch, discord.VoiceChannel):
                            await tgt.create_voice_channel(
                                name=ch.name,
                                category=cat,
                                overwrites=ow,
                                position=ch.position,
                                bitrate=ch.bitrate,
                                user_limit=ch.user_limit
                            )
                        elif isinstance(ch, discord.StageChannel):
                            await tgt.create_stage_channel(
                                name=ch.name,
                                category=cat,
                                overwrites=ow,
                                position=ch.position
                            )
                        elif isinstance(ch, discord.ForumChannel):
                            await tgt.create_forum_channel(
                                name=ch.name,
                                category=cat,
                                overwrites=ow,
                                position=ch.position
                            )
                        
                        self.progress_bar(i + 1, len(all_chs), 'Channels', f'│ {ch.name[:30]}')
                        await asyncio.sleep(0.3)
                    except:
                        pass
                
                self.subsection("PHASE 4: FINALIZING")
                
                self.log("Updating server metadata...", "LOADING")
                try:
                    if src.name:
                        await tgt.edit(name=src.name)
                        self.log(f"Server name updated → {src.name}", "SUCCESS")
                except:
                    pass
                
                try:
                    if src.icon:
                        async with aiohttp.ClientSession() as session:
                            async with session.get(src.icon.url) as resp:
                                if resp.status == 200:
                                    icon_data = await resp.read()
                                    await tgt.edit(icon=icon_data)
                                    self.log("Server icon updated", "SUCCESS")
                except:
                    pass
                
                self.section("ATTACK COMPLETED")
                print(Fore.GREEN + Style.BRIGHT + "    ✓ Clone operation successful")
                print(Fore.LIGHTBLACK_EX + "    Source: " + Fore.CYAN + src.name)
                print(Fore.LIGHTBLACK_EX + "    Target: " + Fore.YELLOW + tgt.name)
                print(Fore.LIGHTBLACK_EX + "    Status: " + Fore.GREEN + "COMPROMISED")
                
                await bot.close()
            
            await bot.start(self.token)
            
        except Exception as e:
            self.log(f"Attack failed: {str(e)}", "ERROR")
    
    async def clone_server(self, src_id, tgt_id):
        if self.token_type == "user":
            await self.clone_user(src_id, tgt_id)
        else:
            await self.clone_bot(src_id, tgt_id)
    
    async def main(self):
        while True:
            self.print_banner()
            self.show_menu()
            
            try:
                choice = self.prompt("user").strip()
                
                if choice == "1" or choice.lower() == "clone":
                    self.section("AUTHENTICATION")
                    token = self.prompt("Enter token").strip()
                    
                    print()
                    if await self.verify_token(token):
                        print()
                        src_id = self.prompt("Source server ID").strip()
                        tgt_id = self.prompt("Target server ID").strip()
                        
                        self.subsection("ATTACK CONFIGURATION")
                        print(Fore.LIGHTBLACK_EX + "    Token Type    " + Fore.WHITE + "│ " + Fore.CYAN + f"{self.token_type.upper()}")
                        print(Fore.LIGHTBLACK_EX + "    Source ID     " + Fore.WHITE + "│ " + Fore.YELLOW + f"{src_id}")
                        print(Fore.LIGHTBLACK_EX + "    Target ID     " + Fore.WHITE + "│ " + Fore.RED + f"{tgt_id}")
                        
                        print()
                        confirm = self.prompt("Launch attack? [y/n]", required=False).strip().lower()
                        
                        if confirm == "y":
                            print()
                            await self.clone_server(src_id, tgt_id)
                        else:
                            self.log("Attack aborted by user", "WARNING")
                    
                    print()
                    input(Fore.LIGHTBLACK_EX + "Press " + Fore.WHITE + "[ENTER]" + Fore.LIGHTBLACK_EX + " to continue...")
                
                elif choice == "0" or choice.lower() == "exit":
                    self.log("Shutting down...", "WARNING")
                    print(Fore.RED + "\n    [!] Session terminated\n")
                    sys.exit(0)
                
                else:
                    self.log("Invalid command", "ERROR")
                    input(Fore.LIGHTBLACK_EX + "Press " + Fore.WHITE + "[ENTER]" + Fore.LIGHTBLACK_EX + " to continue...")
            
            except KeyboardInterrupt:
                print()
                self.log("Keyboard interrupt detected", "WARNING")
                self.log("Terminating session...", "WARNING")
                print(Fore.RED + "\n    [!] Session terminated\n")
                sys.exit(0)
            except Exception as e:
                self.log(f"Critical error: {str(e)}", "ERROR")
                input(Fore.LIGHTBLACK_EX + "Press " + Fore.WHITE + "[ENTER]" + Fore.LIGHTBLACK_EX + " to continue...")

if __name__ == "__main__":
    tool = DiscordCloneTool()
    asyncio.run(tool.main())
