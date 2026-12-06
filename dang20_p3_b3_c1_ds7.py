import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def bt_dang20_p3_b3_c1_ds7(self):
    # Dạng 20: Bài toán ứng dụng Thực tế - Tính độ dày chồng giấy khi gấp đôi liên tiếp
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        so_lan = random.choice([8, 9, 10, 11])
        # Độ dày 1 tờ là 0,1 mm = 0,01 cm
        # Sau n lần gấp: 0,1 * 2^n (mm) = 0,01 * 2^n (cm)
        mm_val = Decimal('0.1') * (Decimal(2) ** so_lan)
        cm_val = mm_val / Decimal(10)
        kq = cm_val.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        mm_str = str(mm_val).replace('.', ',')
        if mm_str.endswith(',0'):
            mm_str = mm_str[:-2]
        cm_str = str(cm_val).replace('.', ',')
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0) rectangle (2.2,0.12);
\\node[below] at (1.1,-0.1) {Ban đầu ($1$ lớp)};
\\draw[line width=1pt, ->] (2.5,0.12)--(3.3,0.12);
\\draw[line width=1pt] (3.6,0) rectangle (5.4,0.12);
\\draw[line width=1pt] (3.6,0.12) rectangle (5.4,0.24);
\\node[below] at (4.5,-0.1) {Gấp lần $1$ ($2^1$ lớp)};
\\draw[line width=1pt, ->] (5.7,0.24)--(6.5,0.24);
\\draw[line width=1pt] (6.8,0) rectangle (8.2,0.12);
\\draw[line width=1pt] (6.8,0.12) rectangle (8.2,0.24);
\\draw[line width=1pt] (6.8,0.24) rectangle (8.2,0.36);
\\draw[line width=1pt] (6.8,0.36) rectangle (8.2,0.48);
\\node[below] at (7.5,-0.1) {Gấp lần $2$ ($2^2$ lớp)};
\\end{tikzpicture}
\\end{center}''')
        
        noidungcauhoi = ('''Một tờ giấy A4 tiêu chuẩn có độ dày khoảng $0,1\\text{ mm}$. Nếu thực hiện gấp đôi tờ giấy này liên tiếp $%s$ lần (mỗi lần gấp số lớp giấy tăng lên gấp đôi như hình minh họa) thì độ dày của chồng giấy thu được bằng bao nhiêu xăng-ti-mét ($\\text{cm}$)? (Làm tròn kết quả đến hàng phần mười).\\\\
%s'''
                         % (so_lan, hinh_ve))
        
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        loigiai = ('''Sau mỗi lần gấp đôi, số lớp giấy tăng lên gấp $2$ lần nên sau $%s$ lần gấp đôi, chồng giấy có tất cả $2^{%s} = %s$ lớp giấy.\\\\
Độ dày của chồng giấy tính theo mi-li-mét là:\\\\
$0,1 \\cdot 2^{%s} = 0,1 \\cdot %s = %s\\text{ (mm)}$.\\\\
Đổi sang đơn vị xăng-ti-mét ($1\\text{ cm} = 10\\text{ mm}$), ta được:\\\\
$%s : 10 = %s \\approx %s\\text{ (cm)}$.'''
                   % (so_lan, so_lan, 2 ** so_lan,
                      so_lan, 2 ** so_lan, mm_str,
                      mm_str, cm_str, kq_str))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
