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

def bt_dang8_p2_b1_c5_hh6(self):
    # Dạng 8: Phân tích hai tam giác đều ghép chung cạnh tạo thành hình thoi (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    a = random.choice([4, 5, 6, 7, 8, 9])
    cv = 4 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,1.4);\n'
        '\\coordinate (%s) at (2.4,0);\n'
        '\\coordinate (%s) at (0,-1.4);\n'
        '\\coordinate (%s) at (-2.4,0);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=1pt] (%s)--(%s);\n'
        '\\fill (%s) circle (1pt) node[above] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d1, d2, d3, d0, d0, d1, d2, d3, d1, d3, d1, d1, d2, d2, d3, d3, d0, d0)
    )

    noidungcauhoi = (
        'Ghép hai tam giác đều $%s%s%s$ và $%s%s%s$ có cạnh bằng $%s\\text{ cm}$ chung cạnh $%s%s$ để tạo thành tứ giác $%s$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (d0, d1, d3, d2, d1, d3, a, d1, d3, ten, tikz)
    )

    l1 = [
        ('\\True Tứ giác $%s$ là hình thoi có độ dài cạnh bằng $%s\\text{ cm}$' % (ten, a),
         'Đúng. Bốn cạnh $%s%s, %s%s, %s%s, %s%s$ đều bằng $%s\\text{ cm}$ nên tứ giác $%s$ là hình thoi cạnh $%s\\text{ cm}$.' % (d0, d1, d1, d2, d2, d3, d3, d0, a, ten, a)),
        ('Tứ giác $%s$ là một hình vuông có độ dài cạnh bằng $%s\\text{ cm}$' % (ten, a),
         'Sai. Trong tam giác đều $%s%s%s$, ta có $\\widehat{%s} = 60^\\circ \\neq 90^\\circ$ nên $%s$ là hình thoi, không phải hình vuông.' % (d0, d1, d3, d0, ten))
    ]
    l2 = [
        ('\\True Hình $%s$ có đúng $2$ trục đối xứng là hai đường thẳng $%s%s$ và $%s%s$' % (ten, d0, d2, d1, d3),
         'Đúng. Vì $%s$ là hình thoi không vuông ($\\widehat{%s} = 60^\\circ$) nên có đúng $2$ trục đối xứng là hai đường chéo $%s%s$ và $%s%s$.' % (ten, d0, d0, d2, d1, d3)),
        ('Đường thẳng $%s%s$ là trục đối xứng duy nhất của tứ giác $%s$' % (d1, d3, ten),
         'Sai. Ngoài đường thẳng $%s%s$, đường thẳng $%s%s$ cũng chia hình thoi $%s$ thành hai phần chồng khít lên nhau nên cũng là trục đối xứng.' % (d1, d3, d0, d2, ten))
    ]
    l3 = [
        ('\\True Số đo góc $\\widehat{%s%s%s} = 120^\\circ$ và khi gấp hình theo $%s%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (d0, d1, d2, d0, d2, d1, d3),
         'Đúng. Ta có $\\widehat{%s%s%s} = 60^\\circ + 60^\\circ = 120^\\circ$ và đường chéo $%s%s$ là trục đối xứng nên gấp theo $%s%s$ thì $%s$ chồng khít lên $%s$.' % (d0, d1, d2, d0, d2, d0, d2, d1, d3)),
        ('Số đo góc $\\widehat{%s%s%s} = 90^\\circ$' % (d0, d1, d2),
         'Sai. Vì $\\widehat{%s%s%s} = 60^\\circ$ và $\\widehat{%s%s%s} = 60^\\circ$ nên $\\widehat{%s%s%s} = 60^\\circ + 60^\\circ = 120^\\circ$.' % (d0, d1, d3, d2, d1, d3, d0, d1, d2))
    ]
    l4 = [
        ('\\True Chu vi của tứ giác $%s$ bằng $%s\\text{ cm}$' % (ten, cv),
         'Đúng. Chu vi hình thoi $%s$ bằng $4 \\cdot %s = %s\\text{ cm}$.' % (ten, a, cv)),
        ('Chu vi của tứ giác $%s$ bằng tổng chu vi hai tam giác đều ban đầu là $%s\\text{ cm}$' % (ten, 6 * a),
         'Sai. Cạnh chung $%s%s$ nằm bên trong tứ giác không tính vào chu vi, nên chu vi tứ giác $%s$ là $4 \\cdot %s = %s\\text{ cm}$.' % (d1, d3, ten, a, cv))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
