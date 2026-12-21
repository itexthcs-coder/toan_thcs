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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang17_p2_b2_c3_ds6(self):
    pos_b = -random.choice([135, 165, 220])
    dist_down = random.choice([45, 55, 65])
    pos_a = pos_b - dist_down
    rise = random.choice([85, 95, 110])
    pos_c = pos_a + rise
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (0,-2.3)--(0,1.2);\n"
        "\\draw[line width=1pt, dashed] (-1.5,0)--(2.5,0);\n"
        "\\fill (0,0) circle (1.5pt) node[right=4pt] {$0\\text{ m}$ (Mực nước biển)};\n"
        "\\fill (0,-1.0) circle (1.8pt) node[left=4pt] {$B$} node[right=4pt] {$%s\\text{ m}$};\n"
        "\\fill (0,-1.9) circle (1.8pt) node[left=4pt] {$A$} node[right=4pt] {Đáy biển};\n"
        "\\draw[->, line width=1pt] (-0.3,-1.0)--(-0.3,-1.9) node[midway, left] {$%s\\text{ m}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (pos_b, dist_down)
    noidungcauhoi = "Một chiếc tàu ngầm cần lặn (theo phương thẳng đứng) xuống điểm $A$ dưới đáy biển. Khi tàu đến điểm $B$ ở độ cao $%s\\text{ m}$ (so với mực nước biển), máy đo báo tàu còn cách $A$ một khoảng $%s\\text{ m}$. Sau khi chạm đáy $A$, tàu nổi lên trên $%s\\text{ m}$ đến điểm $C$.\n" % (pos_b, dist_down, rise) + tikz
    list_nb = [
        ("\\True Quá trình lặn xuống thêm $%s\\text{ m}$ từ điểm $B$ ứng với cộng thêm số nguyên âm $-%s$" % (dist_down, dist_down),
         "Đi xuống dưới sâu thêm $%s\\text{ m}$ là di chuyển theo chiều âm nên độ cao mới là $(%s) + (-%s)$." % (dist_down, pos_b, dist_down)),
        ("Điểm $A$ nằm ở độ cao cao hơn điểm $B$ trên trục thẳng đứng" % (),
         "Sai vì $A$ nằm sâu hơn $B$ dưới đáy biển.")
    ]
    list_th = [
        ("\\True Độ cao của điểm $A$ dưới đáy biển là $%s\\text{ m}$" % pos_a,
         "Áp dụng cộng hai số nguyên âm: $(%s) + (-%s) = %s\\text{ m}$." % (pos_b, dist_down, pos_a)),
        ("Độ cao của điểm $A$ là $%s\\text{ m}$" % (pos_b + dist_down),
         "Sai vì điểm $A$ sâu hơn $B$ nên phần số tự nhiên của độ sâu phải tăng lên thành $%s + %s = %s\\text{ m}$, tức $%s\\text{ m}$." % (-pos_b, dist_down, -pos_a, pos_a))
    ]
    list_vd = [
        ("\\True Khi nổi từ $A$ lên $%s\\text{ m}$ để đến điểm $C$, độ cao của điểm $C$ là $%s\\text{ m}$" % (rise, pos_c),
         "Cộng hai số nguyên khác dấu: $(%s) + %s = %s\\text{ m}$." % (pos_a, rise, pos_c)),
        ("Khi ở điểm $C$, tàu ngầm đã trồi lên trên mực nước biển" % (),
         "Sai vì $%s < 0$ nên tàu vẫn đang nằm dưới mực nước biển." % pos_c)
    ]
    list_vdc = [
        ("\\True Khoảng cách thẳng đứng giữa điểm $B$ và điểm $C$ là $%s\\text{ m}$" % abs(pos_c - pos_b),
         "Tính hiệu độ cao: $(%s) - (%s) = %s\\text{ m}$." % (pos_c, pos_b, pos_c - pos_b)),
        ("Để tàu từ $C$ nổi lên đúng mực nước biển ($0\\text{ m}$), tàu cần nổi thêm $%s\\text{ m}$" % (-pos_b),
         "Sai vì ở độ cao $%s\\text{ m}$, tàu cần nổi lên đúng $%s\\text{ m}$ mới tới $0\\text{ m}$." % (pos_c, -pos_c))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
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
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
