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

def bt_dang18_p2_b2_c10_hh7(self):
    a = random.choice([1.8, 2.0, 2.4])
    b = random.choice([1.0, 1.2, 1.4])
    h_day = random.choice([1.5, 2.0])
    h_muong = random.choice([15, 20, 25])
    s_day = 0.5 * (a + b) * h_day
    V = s_day * h_muong
    gia = random.choice([40, 50, 60])
    tien = V * gia
    a_s, b_s, hd_s, sd_s, V_s, tien_s = fmt_num(a), fmt_num(b), fmt_num(h_day), fmt_num(s_day), fmt_num(V), fmt_num(tien)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.72, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,1.4);\n'
        '\\coordinate (C) at (3.2,1.4);\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (B) at (2.4,0);\n'
        '\\coordinate (D1) at (3.4,3.0);\n'
        '\\coordinate (C1) at (6.6,3.0);\n'
        '\\coordinate (A1) at (4.2,1.6);\n'
        '\\coordinate (B1) at (5.8,1.6);\n'
        '\\draw[line width=1pt] (D)--(A)--(B)--(C)--cycle (C)--(C1)--(D1)--(D) (B)--(B1)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1);\n'
        '\\node[above] at (1.6,1.4) {$%s\\text{ m}$};\n'
        '\\node[below] at (1.6,0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (4.1,0.8) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a_s, b_s, str(h_muong))
    noidungcauhoi = ('Người ta đào một đoạn mương dẫn nước có dạng hình lăng trụ đứng tứ giác dài $%s\\text{ m}$, sâu $%s\\text{ m}$, bề mặt trên của mương rộng $%s\\text{ m}$ và đáy mương rộng $%s\\text{ m}$ (như hình vẽ). Biết chi phí đào mỗi mét khối đất là $%s$ nghìn đồng.\n%s' % (str(h_muong), hd_s, a_s, b_s, str(gia), tikz_code))
    list_1 = ['\\True Mặt cắt ngang của đoạn mương là hình thang có diện tích bằng $%s\\text{ m}^2$' % sd_s, 'Mặt cắt ngang của đoạn mương là hình thang có diện tích bằng $%s\\text{ m}^2$' % fmt_num((a + b) * h_day)]
    lg_1 = 'Diện tích mặt cắt ngang hình thang là $S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ m}^2$.' % (a_s, b_s, hd_s, sd_s)

    list_2 = ['\\True Thể tích đất cần đào lên bằng $%s\\text{ m}^3$' % V_s, 'Thể tích đất cần đào lên bằng $%s\\text{ m}^3$' % fmt_num(V * 2)]
    lg_2 = 'Thể tích đất đào lên là $V = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ m}^3$.' % (sd_s, str(h_muong), V_s)

    list_3 = ['\\True Đoạn mương có thể chứa tối đa $%s$ lít nước' % fmt_num(V * 1000), 'Đoạn mương có thể chứa tối đa $%s$ lít nước' % V_s]
    lg_3 = 'Đổi $%s\\text{ m}^3 = %s \\cdot 1000 = %s$ lít.' % (V_s, V_s, fmt_num(V * 1000))

    list_4 = ['\\True Chi phí đào đoạn mương trên là $%s$ nghìn đồng' % tien_s, 'Chi phí đào đoạn mương trên là $%s$ nghìn đồng' % fmt_num(s_day * gia)]
    lg_4 = 'Chi phí đào đất là $%s \\cdot %s = %s$ (nghìn đồng).' % (V_s, str(gia), tien_s)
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
