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

def bt_dang3_p2_b1_c10_hh7(self):
    b = random.randint(3, 6)
    a = random.randint(b + 2, b + 6)
    c = random.randint(3, 7)
    s_day = a * b
    s_xq = 2 * (a + b) * c
    s_tp = s_xq + 2 * s_day
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6)--(7.2,1.6)--(7.2,3.4)--(0,3.4)--cycle;\n'
        '\\draw[line width=1pt] (1.4,0)--(3.6,0)--(3.6,5.0)--(1.4,5.0)--cycle;\n'
        '\\draw[line width=1pt] (5.0,1.6)--(5.0,3.4);\n'
        '\\node at (0.7,2.5) {$(1)$};\n'
        '\\node at (2.5,2.5) {$(2)$};\n'
        '\\node at (4.3,2.5) {$(3)$};\n'
        '\\node at (6.1,2.5) {$(4)$};\n'
        '\\node at (2.5,4.2) {$(5)$};\n'
        '\\node at (2.5,0.8) {$(6)$};\n'
        '\\node[below] at (0.7,1.6) {$%s\\text{ cm}$};\n'
        '\\node[below] at (2.5,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (4.3,1.6) {$%s\\text{ cm}$};\n'
        '\\node[below] at (6.1,1.6) {$%s\\text{ cm}$};\n'
        '\\node[right] at (7.2,2.5) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(b), str(a), str(b), str(a), str(c))
    noidungcauhoi = ('Cho hình khai triển của một hình hộp chữ nhật gồm $6$ hình chữ nhật được đánh số $(1), (2), (3), (4), (5), (6)$ với các kích thước như hình vẽ.\n%s' % tikz_code)
    list_1 = ['\\True Các hình $(1), (2), (3), (4)$ là bốn mặt xung quanh của hình hộp chữ nhật', 'Các hình $(1)$ và $(3)$ là hai mặt đáy của hình hộp chữ nhật']
    lg_1 = 'Khi gấp lại, dải liên tiếp bốn hình $(1), (2), (3), (4)$ tạo thành bốn mặt bên, còn $(5)$ và $(6)$ là hai mặt đáy.'

    list_2 = ['\\True Mỗi mặt đáy $(5)$ và $(6)$ có diện tích bằng $%s\\text{ cm}^2$' % str(s_day), 'Diện tích mặt đáy $(5)$ bằng $%s\\text{ cm}^2$' % str(a * c)]
    lg_2 = 'Mỗi mặt đáy $(5), (6)$ có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, nên có diện tích bằng $%s \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(b), str(a), str(b), str(s_day))

    list_3 = ['\\True Tổng diện tích bốn hình $(1), (2), (3), (4)$ bằng $%s\\text{ cm}^2$' % str(s_xq), 'Diện tích xung quanh của hình hộp chữ nhật bằng $%s\\text{ cm}^2$' % str((a + b) * c)]
    lg_3 = 'Tổng diện tích bốn mặt bên là diện tích xung quanh $S_{\\text{xq}} = 2 \\cdot (%s + %s) \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(b), str(c), str(s_xq))

    list_4 = ['\\True Tổng diện tích cả $6$ hình chữ nhật trên hình khai triển bằng $%s\\text{ cm}^2$' % str(s_tp), 'Tổng diện tích cả $6$ hình chữ nhật trên hình khai triển bằng $%s\\text{ cm}^2$' % str(s_xq + s_day)]
    lg_4 = 'Tổng diện tích cả hình khai triển là $S_{\\text{tp}} = S_{\\text{xq}} + 2S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ cm}^2$.' % (str(s_xq), str(s_day), str(s_tp))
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
