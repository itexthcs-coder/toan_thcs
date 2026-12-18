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

def bt_dang2_p2_b2_c10_hh7(self):
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    a, b, c_hyp = random.choice(triples)
    h = random.randint(4, 11)
    C = a + b + c_hyp
    sxq = C * h
    s_day = (a * b) // 2
    stp = sxq + 2 * s_day
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.66, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6.6,0)--(6.6,2.6)--(0,2.6)--cycle;\n'
        '\\draw[line width=1pt] (2.2,0)--(2.2,2.6) (4.6,0)--(4.6,2.6);\n'
        '\\draw[line width=1pt] (0,2.6)--(1.1,4.0)--(2.2,2.6);\n'
        '\\draw[line width=1pt] (0,0)--(1.1,-1.4)--(2.2,0);\n'
        '\\node at (1.1,1.3) {$(1)$};\n'
        '\\node at (3.4,1.3) {$(2)$};\n'
        '\\node at (5.6,1.3) {$(3)$};\n'
        '\\node[below] at (1.1,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (3.4,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (5.6,0) {$%s\\text{ cm}$};\n'
        '\\node[right] at (6.6,1.3) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), str(c_hyp), str(h))
    noidungcauhoi = ('Cho hình khai triển của một hình lăng trụ đứng có đáy là tam giác vuông (hai cạnh góc vuông $%s\\text{ cm}, %s\\text{ cm}$ và cạnh huyền $%s\\text{ cm}$) với các kích thước như hình vẽ.\n%s' % (str(a), str(b), str(c_hyp), tikz_code))
    list_1 = ['\\True Chu vi một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(C), 'Chu vi một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(a + b)]
    lg_1 = 'Chu vi một đáy tam giác là $%s + %s + %s = %s\\text{ cm}$.' % (str(a), str(b), str(c_hyp), str(C))

    list_2 = ['\\True Tổng diện tích ba hình chữ nhật $(1), (2), (3)$ bằng $%s\\text{ cm}^2$' % str(sxq), 'Tổng diện tích ba hình chữ nhật $(1), (2), (3)$ bằng $%s\\text{ cm}^2$' % str((a + b) * h)]
    lg_2 = 'Tổng diện tích ba mặt bên là $S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ cm}^2$.' % (str(C), str(h), str(sxq))

    list_3 = ['\\True Diện tích mỗi tam giác đáy bằng $%s\\text{ cm}^2$' % str(s_day), 'Diện tích mỗi tam giác đáy bằng $%s\\text{ cm}^2$' % str(a * b)]
    lg_3 = 'Diện tích đáy tam giác vuông là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(b), str(s_day))

    list_4 = ['\\True Diện tích toàn phần của hình khai triển bằng $%s\\text{ cm}^2$' % str(stp), 'Diện tích toàn phần của hình khai triển bằng $%s\\text{ cm}^2$' % str(sxq + s_day)]
    lg_4 = 'Diện tích toàn phần gồm ba mặt bên và hai mặt đáy: $S_{\\text{tp}} = %s + 2 \\cdot %s = %s\\text{ cm}^2$.' % (str(sxq), str(s_day), str(stp))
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
