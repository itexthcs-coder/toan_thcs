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

def bt_dang4_p2_b1_c1_ds6(self):
    vals = random.sample(range(1, 15), 6)
    p1, p2, p3, p4 = sorted(vals[:4])
    q1, q2 = vals[4], vals[5]
    tong = p1 + p2 + p3 + p4

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (2,1.1) ellipse (2.0 and 1.1);\n'
        '\\coordinate (A1) at (0.8,1.4);\n'
        '\\coordinate (A2) at (1.9,1.7);\n'
        '\\coordinate (A3) at (1.7,0.6);\n'
        '\\coordinate (A4) at (3.1,1.1);\n'
        '\\coordinate (B1) at (4.5,1.6);\n'
        '\\coordinate (B2) at (4.6,0.6);\n'
        '\\fill (A1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A3) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A4) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B2) circle (1pt) node[right] {$%s$};\n'
        '\\node[left] at (0,1.1) {$P$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(p1), str(p2), str(p3), str(p4), str(q1), str(q2))
    )

    noidungcauhoi = ('Quan sát hình vẽ biểu diễn tập hợp $P$ dưới đây và xét tính đúng sai của các khẳng định sau:\n%s' % tikz)

    list_nb_da_1 = [
        '\\True $%s \\in P$ và $%s \\notin P$' % (p2, q1),
        '$%s \\in P$ và $%s \\notin P$' % (q1, p2),
    ]
    loigiai_nb_1 = ('Số $%s$ nằm bên trong đường cong kín nên $%s \\in P$; số $%s$ nằm bên ngoài nên $%s \\notin P$.' % (p2, p2, q1, q1))

    list_th_da_1 = [
        '\\True Cách viết tập hợp $P$ bằng cách liệt kê phần tử là $P = \\{%s; %s; %s; %s\\}$' % (p1, p2, p3, p4),
        'Cách viết tập hợp $P$ bằng cách liệt kê phần tử là $P = \\{%s; %s; %s; %s; %s\\}$' % (p1, p2, p3, p4, q2),
    ]
    loigiai_th_1 = ('Tập hợp $P$ chỉ gồm các phần tử nằm bên trong vòng kín, nên $P = \\{%s; %s; %s; %s\\}$.' % (p1, p2, p3, p4))

    list_vd_da_1 = [
        '\\True Tập hợp $P$ có $4$ phần tử và mọi phần tử của $P$ đều thuộc $\\mathbb{N}^*$',
        'Tập hợp $P$ có $6$ phần tử',
    ]
    loigiai_vd_1 = ('Đếm các phần tử bên trong vòng kín ta thấy $P$ có $4$ phần tử đều là số tự nhiên khác $0$ nên thuộc $\\mathbb{N}^*$.')

    list_vdc_da_1 = [
        '\\True Tổng các phần tử của tập hợp $P$ bằng $%s$' % tong,
        'Tổng các phần tử của tập hợp $P$ bằng $%s$' % (tong + q1),
    ]
    loigiai_vdc_1 = ('Tổng các phần tử của $P$ là $%s + %s + %s + %s = %s$.' % (p1, p2, p3, p4, tong))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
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
