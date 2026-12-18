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

def bt_dang1_p2_b1_c10_hh7(self):
    c = random.randint(3, 6)
    b = random.randint(c + 1, c + 4)
    a = random.randint(b + 1, b + 5)
    s_day = a * b
    s_ben = b * c
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (4.8,1.1);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (B1) at (0,2.4);\n'
        '\\coordinate (C1) at (3.6,2.4);\n'
        '\\coordinate (D1) at (4.8,3.5);\n'
        '\\coordinate (A1) at (1.2,3.5);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        "\\fill (A1) circle (1pt) node[above] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[below right] {$C'$};\n"
        "\\fill (D1) circle (1pt) node[above right] {$D'$};\n"
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ("Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $AA' = %s\\text{ cm}$ (như hình vẽ).\n%s" % (str(a), str(b), str(c), tikz_code))
    list_1 = ["\\True Bốn cạnh bên $AA', BB', CC', DD'$ song song và cùng bằng $%s\\text{ cm}$" % str(c), "Độ dài cạnh bên $CC'$ bằng $%s\\text{ cm}$" % str(b)]
    lg_1 = "Trong hình hộp chữ nhật $ABCD.A'B'C'D'$, các cạnh bên $AA', BB', CC', DD'$ song song và bằng nhau, cùng bằng $%s\\text{ cm}$." % str(c)

    list_2 = ["\\True Hình hộp chữ nhật có $4$ đường chéo là $AC', BD', CA', DB'$", "Đoạn thẳng $AC$ là một đường chéo của hình hộp chữ nhật"]
    lg_2 = "Hình hộp chữ nhật $ABCD.A'B'C'D'$ có $4$ đường chéo là $AC', BD', CA', DB'$ (còn $AC$ chỉ là đường chéo mặt đáy)."

    list_3 = ["\\True Diện tích hai mặt đáy $ABCD$ và $A'B'C'D'$ đều bằng $%s\\text{ cm}^2$" % str(s_day), "Diện tích mặt đáy $ABCD$ bằng $%s\\text{ cm}^2$" % str(2 * (a + b))]
    lg_3 = "Mặt đáy $ABCD$ (và $A'B'C'D'$) là hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, nên có diện tích $%s \\cdot %s = %s\\text{ cm}^2$." % (str(a), str(b), str(a), str(b), str(s_day))

    list_4 = ["\\True Diện tích mặt bên $BCC'B'$ bằng $%s\\text{ cm}^2$" % str(s_ben), "Diện tích mặt bên $BCC'B'$ bằng $%s\\text{ cm}^2$" % str(a * c)]
    lg_4 = "Mặt bên $BCC'B'$ là hình chữ nhật có các cạnh $BC = %s\\text{ cm}$ và $BB' = %s\\text{ cm}$, nên diện tích bằng $%s \\cdot %s = %s\\text{ cm}^2$." % (str(b), str(c), str(b), str(c), str(s_ben))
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
