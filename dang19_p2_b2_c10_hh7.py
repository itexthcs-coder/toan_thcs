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

def bt_dang19_p2_b2_c10_hh7(self):
    L = random.choice([20, 25, 30])
    W = random.choice([8, 10, 12])
    d1 = 2
    d2 = random.choice([2, 3])
    a_vat = random.choice([6, 8, 10])
    v_top = L * W * d1
    s_tri = (d2 * a_vat) // 2
    v_bot = s_tri * W
    v_tot = v_top + v_bot
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.68, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (5.6,0);\n'
        '\\coordinate (C) at (7.0,1.2);\n'
        '\\coordinate (D) at (1.4,1.2);\n'
        '\\coordinate (E) at (0,-1.2);\n'
        '\\coordinate (F) at (1.8,-1.2);\n'
        '\\coordinate (G) at (3.2,0);\n'
        '\\coordinate (A1) at (0,-0.6);\n'
        '\\coordinate (B1) at (5.6,-0.6);\n'
        '\\coordinate (C1) at (7.0,0.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(E)--(F)--(B1)--(B) (B1)--(C1)--(C);\n'
        '\\draw[line width=1pt, dashed] (A1)--(B1) (E)--(G) (F)--(G);\n'
        '\\node[above] at (4.2,1.2) {$%s\\text{ m}$};\n'
        '\\node[left] at (0.7,0.6) {$%s\\text{ m}$};\n'
        '\\node[right] at (7.0,0.9) {$%s\\text{ m}$};\n'
        '\\node[below] at (0.9,-1.2) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(L), str(W), str(d1), str(a_vat))
    noidungcauhoi = ('Một bể bơi được ghép từ một phần hình hộp chữ nhật ở phía trên (dài $%s\\text{ m}$, rộng $%s\\text{ m}$, sâu $%s\\text{ m}$) và một phần hình lăng trụ đứng tam giác vuông ở phía dưới sâu thêm $%s\\text{ m}$ với đáy vát dài $%s\\text{ m}$, rộng bể $%s\\text{ m}$ (minh họa như hình vẽ).\n%s' % (str(L), str(W), str(d1), str(d2), str(a_vat), str(W), tikz_code))
    list_1 = ['\\True Thể tích phần bể hình hộp chữ nhật phía trên bằng $%s\\text{ m}^3$' % str(v_top), 'Thể tích phần bể hình hộp chữ nhật phía trên bằng $%s\\text{ m}^3$' % str(L * W * (d1 + d2))]
    lg_1 = 'Thể tích phần hình hộp chữ nhật là $%s \\cdot %s \\cdot %s = %s\\text{ m}^3$.' % (str(L), str(W), str(d1), str(v_top))

    list_2 = ['\\True Diện tích mặt đáy tam giác vuông của phần lăng trụ phía dưới bằng $%s\\text{ m}^2$' % str(s_tri), 'Diện tích mặt đáy tam giác vuông của phần lăng trụ phía dưới bằng $%s\\text{ m}^2$' % str(d2 * a_vat)]
    lg_2 = 'Mặt cắt tam giác vuông có hai cạnh góc vuông $%s\\text{ m}$ và $%s\\text{ m}$, nên diện tích là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.' % (str(d2), str(a_vat), str(d2), str(a_vat), str(s_tri))

    list_3 = ['\\True Thể tích phần lăng trụ đứng tam giác phía dưới bằng $%s\\text{ m}^3$' % str(v_bot), 'Thể tích phần lăng trụ đứng tam giác phía dưới bằng $%s\\text{ m}^3$' % str(2 * v_bot)]
    lg_3 = 'Thể tích phần lăng trụ đứng tam giác là $%s \\cdot %s = %s\\text{ m}^3$.' % (str(s_tri), str(W), str(v_bot))

    list_4 = ['\\True Khi bể đầy ắp nước, lượng nước chứa được là $%s\\text{ m}^3$' % str(v_tot), 'Khi bể đầy ắp nước, lượng nước chứa được là $%s\\text{ m}^3$' % str(v_top)]
    lg_4 = 'Tổng lượng nước khi bể đầy là $%s + %s = %s\\text{ m}^3$.' % (str(v_top), str(v_bot), str(v_tot))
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
