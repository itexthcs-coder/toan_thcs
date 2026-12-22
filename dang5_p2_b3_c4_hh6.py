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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang5_p2_b3_c4_hh6(self):
    combos = [
        (12, 6, 9, 8),
        (15, 8, 12, 10),
        (10, 6, 12, 5),
        (16, 6, 12, 8),
        (18, 8, 12, 12),
        (20, 6, 15, 8),
        (14, 9, 21, 6),
    ]
    ad, bh, cd, bk = random.choice(combos)
    cv = 2 * (ad + cd)
    dt = ad * bh

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (D) at (3.6,0);\n'
        '\\coordinate (B) at (1.0,2.0); \\coordinate (C) at (4.6,2.0);\n'
        '\\coordinate (H) at (1.0,0); \\coordinate (K) at (2.8,1.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H);\n'
        '\\draw[line width=1pt] (1.0,0.22)--(1.22,0.22)--(1.22,0);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình bình hành $ABCD$ có cạnh $AD = %s\\text{ cm}$, cạnh $AB = %s\\text{ cm}$ và đường cao $BH$ ứng với cạnh $AD$ dài $%s\\text{ cm}$ (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (ad, cd, bh, tikz)
    )

    p1 = [
        ('\\True Cạnh $BC$ dài $%s\\text{ cm}$ và cạnh $CD$ dài $%s\\text{ cm}$' % (ad, cd),
         'Đúng. Trong hình bình hành $ABCD$, các cạnh đối bằng nhau nên $BC = AD = %s\\text{ (cm)}$ và $CD = AB = %s\\text{ (cm)}$.' % (ad, cd)),
        ('Cạnh $BC$ dài $%s\\text{ cm}$ và cạnh $CD$ dài $%s\\text{ cm}$' % (cd, ad),
         'Sai. $BC$ đối diện với $AD$ nên $BC = AD = %s\\text{ (cm)}$; $CD$ đối diện với $AB$ nên $CD = AB = %s\\text{ (cm)}$.' % (ad, cd)),
    ]
    p2 = [
        ('\\True Chu vi hình bình hành $ABCD$ bằng $%s\\text{ cm}$' % cv,
         'Đúng. Chu vi hình bình hành là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (ad, cd, cv)),
        ('Chu vi hình bình hành $ABCD$ bằng $%s\\text{ cm}$' % (ad + cd),
         'Sai. Chu vi hình bình hành là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$ (không phải nửa chu vi $%s\\text{ cm}$).' % (ad, cd, cv, ad + cd)),
    ]
    p3 = [
        ('\\True Diện tích hình bình hành $ABCD$ bằng $%s\\text{ cm}^2$' % dt,
         'Đúng. Diện tích hình bình hành là $AD \\cdot BH = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (ad, bh, dt)),
        ('Diện tích hình bình hành $ABCD$ bằng $%s\\text{ cm}^2$' % (cd * bh),
         'Sai. Đường cao $BH = %s\\text{ cm}$ ứng với cạnh đáy $AD = %s\\text{ cm}$ nên diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (bh, ad, ad, bh, dt)),
    ]
    p4 = [
        ('\\True Đường cao ứng với cạnh $CD$ của hình bình hành $ABCD$ có độ dài bằng $%s\\text{ cm}$' % bk,
         'Đúng. Đường cao ứng với cạnh $CD$ bằng $S : CD = %s : %s = %s\\text{ (cm)}$.' % (dt, cd, bk)),
        ('Đường cao ứng với cạnh $CD$ của hình bình hành $ABCD$ có độ dài bằng $%s\\text{ cm}$' % (bk + 2),
         'Sai. Vì diện tích bằng $%s\\text{ cm}^2$ và $CD = %s\\text{ cm}$ nên đường cao ứng với $CD$ là $%s : %s = %s\\text{ (cm)}$.' % (dt, cd, dt, cd, bk)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
