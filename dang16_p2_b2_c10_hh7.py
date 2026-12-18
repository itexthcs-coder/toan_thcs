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


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang16_p2_b2_c10_hh7(self):
    k = random.choice([0.4, 0.5, 1.0])
    # Bộ 3-4-5: ha=3k, half_a=4k (a=8k), b=5k
    a = 8 * k
    ha = 3 * k
    b = 5 * k
    h = random.choice([4, 5, 6])
    s_day = 0.5 * a * ha
    V = s_day * h
    s_dat = a * h
    s_vai = 2 * b * h + 2 * s_day
    a_s, ha_s, b_s = fmt_num(a), fmt_num(ha), fmt_num(b)
    sd_s, V_s, sdat_s, svai_s = fmt_num(s_day), fmt_num(V), fmt_num(s_dat), fmt_num(s_vai)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.76, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (A) at (1.4,1.6);\n'
        '\\coordinate (B1) at (3.2,1.2);\n'
        '\\coordinate (C1) at (6.0,1.2);\n'
        '\\coordinate (A1) at (4.6,2.8);\n'
        '\\coordinate (H) at (1.4,0);\n'
        '\\draw[line width=1pt] (B)--(C)--(A)--cycle (C)--(C1)--(A1)--(A);\n'
        '\\draw[line width=1pt, dashed] (B)--(B1)--(C1) (B1)--(A1) (A)--(H);\n'
        '\\node[below] at (1.4,0) {$%s\\text{ m}$};\n'
        '\\node[right] at (1.4,0.8) {$%s\\text{ m}$};\n'
        '\\node[above right] at (5.3,2.0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (4.4,0.6) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a_s, ha_s, b_s, str(h))
    noidungcauhoi = ('Một chiếc lều trại hè có dạng hình lăng trụ đứng tam giác cân dài $%s\\text{ m}$, chiều rộng mặt tiếp đất $%s\\text{ m}$, chiều cao từ đỉnh lều xuống mặt đất là $%s\\text{ m}$ và độ dài mỗi mái nghiêng là $%s\\text{ m}$ (như hình vẽ).\n%s' % (str(h), a_s, ha_s, b_s, tikz_code))
    list_1 = ['\\True Diện tích một mặt tam giác ở đầu lều bằng $%s\\text{ m}^2$' % sd_s, 'Diện tích một mặt tam giác ở đầu lều bằng $%s\\text{ m}^2$' % fmt_num(a * ha)]
    lg_1 = 'Diện tích mặt đáy tam giác là $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.' % (a_s, ha_s, sd_s)

    list_2 = ['\\True Thể tích khoảng không bên trong lều bằng $%s\\text{ m}^3$' % V_s, 'Thể tích khoảng không bên trong lều bằng $%s\\text{ m}^3$' % fmt_num(V * 2)]
    lg_2 = 'Thể tích khoảng không bên trong lều là $V = %s \\cdot %s = %s\\text{ m}^3$.' % (sd_s, str(h), V_s)

    list_3 = ['\\True Diện tích phần mặt tiếp đất của lều bằng $%s\\text{ m}^2$' % sdat_s, 'Diện tích phần mặt tiếp đất của lều bằng $%s\\text{ m}^2$' % fmt_num(b * h)]
    lg_3 = 'Mặt tiếp đất là hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$, có diện tích $%s \\cdot %s = %s\\text{ m}^2$.' % (a_s, str(h), a_s, str(h), sdat_s)

    list_4 = ['\\True Nếu phủ vải bạt bốn phía (hai mái nghiêng và hai đầu tam giác, trừ mặt tiếp đất) thì diện tích vải cần dùng là $%s\\text{ m}^2$' % svai_s, 'Diện tích vải bạt cần dùng (trừ mặt tiếp đất) là $%s\\text{ m}^2$' % fmt_num(2 * b * h)]
    lg_4 = 'Diện tích vải gồm hai mái nghiêng $2 \\cdot %s \\cdot %s = %s\\text{ m}^2$ và hai đầu tam giác $2 \\cdot %s = %s\\text{ m}^2$, tổng bằng $%s\\text{ m}^2$.' % (b_s, str(h), fmt_num(2 * b * h), sd_s, fmt_num(2 * s_day), svai_s)
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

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
