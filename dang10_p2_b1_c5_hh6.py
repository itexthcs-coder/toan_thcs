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

def bt_dang10_p2_b1_c5_hh6(self):
    # Dạng 10: Phân tích tính đối xứng của bốn hình trên lưới ô vuông (kiểu Bài 5.4, TikZ)
    names = ['Hình $1$', 'Hình $2$', 'Hình $3$', 'Hình $4$']
    # Cac mau co so truc lan luot: 0, 1, 2, 4
    specs = [
        ('h0', 0, '\\draw[step=0.45cm, black!25, very thin] (0,0) grid (2.25,2.25);\n\\draw[line width=1pt, fill=black!12] (0.45,0.45)--(1.35,0.45)--(1.8,1.8)--(0.9,1.8)--cycle;'),
        ('h1', 1, '\\draw[step=0.45cm, black!25, very thin] (0,0) grid (2.25,2.25);\n\\draw[line width=1pt, fill=black!12] (0.45,0.45)--(1.8,0.45)--(1.35,1.8)--(0.9,1.8)--cycle;'),
        ('h2', 2, '\\draw[step=0.45cm, black!25, very thin] (0,0) grid (2.25,2.25);\n\\draw[line width=1pt, fill=black!12] (0.45,0.45)--(1.8,0.45)--(1.8,1.35)--(0.45,1.35)--cycle;'),
        ('h4', 4, '\\draw[step=0.45cm, black!25, very thin] (0,0) grid (2.25,2.25);\n\\draw[line width=1pt, fill=black!12] (0.9,0.45)--(1.35,0.45)--(1.35,0.9)--(1.8,0.9)--(1.8,1.35)--(1.35,1.35)--(1.35,1.8)--(0.9,1.8)--(0.9,1.35)--(0.45,1.35)--(0.45,0.9)--(0.9,0.9)--cycle;')
    ]
    random.shuffle(specs)
    map_name = {}
    for idx, sp in enumerate(specs):
        map_name[sp[0]] = names[idx]

    # Ve 4 hinh tren 1 hang ngang hoac 2x2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n%s\n\\node[below] at (1.125,-0.1) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(2.9,0)}]\n%s\n\\node[below] at (1.125,-0.1) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(5.8,0)}]\n%s\n\\node[below] at (1.125,-0.1) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(8.7,0)}]\n%s\n\\node[below] at (1.125,-0.1) {%s};\n\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (specs[0][2], names[0], specs[1][2], names[1], specs[2][2], names[2], specs[3][2], names[3])
    )

    n0, n1, n2, n4 = map_name['h0'], map_name['h1'], map_name['h2'], map_name['h4']

    noidungcauhoi = (
        'Quan sát bốn hình vẽ trên lưới ô vuông dưới đây. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (tikz)
    )

    l1 = [
        ('\\True %s là hình duy nhất không có trục đối xứng' % (n0),
         'Đúng. %s là hình bình hành cạnh $2$ ô và đáy nghiêng nên không có trục đối xứng; các hình còn lại đều có từ $1$ trục đối xứng trở lên.' % (n0)),
        ('%s là hình không có trục đối xứng' % (n1),
         'Sai. %s là hình thang cân trên lưới ô vuông nên có $1$ trục đối xứng thẳng đứng; hình không có trục đối xứng là %s.' % (n1, n0))
    ]
    l2 = [
        ('\\True %s có đúng $1$ trục đối xứng thẳng đứng' % (n1),
         'Đúng. %s là hình thang cân có đáy lớn $3$ ô, đáy nhỏ $1$ ô và trục đối xứng thẳng đứng đi qua chính giữa hai đáy.' % (n1)),
        ('%s có đúng $2$ trục đối xứng' % (n1),
         'Sai. %s là hình thang cân có hai đáy không bằng nhau nên chỉ có đúng $1$ trục đối xứng.' % (n1))
    ]
    l3 = [
        ('\\True %s là hình chữ nhật kích thước $3 \\times 2$ ô nên có đúng $2$ trục đối xứng' % (n2),
         'Đúng. %s là hình chữ nhật không vuông ($3$ ô $\\times 2$ ô) nên có đúng $2$ trục đối xứng đi qua trung điểm các cặp cạnh đối diện.' % (n2)),
        ('%s có $4$ trục đối xứng' % (n2),
         'Sai. %s có chiều dài $3$ ô, chiều rộng $2$ ô (không phải hình vuông) nên chỉ có $2$ trục đối xứng.' % (n2))
    ]
    l4 = [
        ('\\True %s có đúng $4$ trục đối xứng và tổng số trục đối xứng của cả bốn hình là $7$' % (n4),
         'Đúng. %s là hình chữ thập đều $4$ nhánh bằng nhau nên có $4$ trục đối xứng. Tổng số trục đối xứng của bốn hình là $0 + 1 + 2 + 4 = 7$.' % (n4)),
        ('Tổng số trục đối xứng của cả bốn hình đã cho bằng $6$',
         'Sai. Số trục đối xứng của %s, %s, %s, %s lần lượt là $0, 1, 2, 4$, tổng cộng bằng $7$.' % (n0, n1, n2, n4))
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
