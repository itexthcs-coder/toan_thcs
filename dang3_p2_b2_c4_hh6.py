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


def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang3_p2_b2_c4_hh6(self):
    a = random.randint(6, 14)
    b = random.randint(3, a - 1)
    m = random.randint(4, 9)
    n = random.randint(2, m - 1)
    alpha = random.choice([55, 60, 65, 70, 75])
    cv = 2 * (a + b)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (B) at (2.8,0);\n'
        '\\coordinate (C) at (3.8,1.5); \\coordinate (D) at (1.0,1.5);\n'
        '\\coordinate (I) at (1.9,0.75);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (I) circle (1pt) node[above=3pt] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}, BC = %s\\text{ cm}$, $\\widehat{A} = %s^\\circ$ và hai đường chéo $AC = %s\\text{ cm}, BD = %s\\text{ cm}$ cắt nhau tại $I$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, b, alpha, 2 * m, 2 * n, tikz))

    l1 = [
        '\\True Điểm $I$ là trung điểm của cả $AC$ và $BD$ nên $IA = %s\\text{ cm}$ và $IB = %s\\text{ cm}$' % (m, n),
        'Độ dài đoạn $IA = %s\\text{ cm}$ và $IB = %s\\text{ cm}$' % (2 * m, 2 * n)
    ]
    lg1 = ('Trong hình bình hành $ABCD$, hai đường chéo cắt nhau tại trung điểm của mỗi đường nên $IA = IC = %s : 2 = %s\\text{ (cm)}$ và $IB = ID = %s : 2 = %s\\text{ (cm)}$.' % (2 * m, m, 2 * n, n))

    l2 = [
        '\\True Chu vi của hình bình hành $ABCD$ bằng $%s\\text{ cm}$' % (cv),
        'Chu vi của hình bình hành $ABCD$ bằng $%s\\text{ cm}$' % (4 * a)
    ]
    lg2 = ('Vì các cạnh đối của hình bình hành bằng nhau nên $CD = AB = %s\\text{ cm}$ và $AD = BC = %s\\text{ cm}$. Chu vi là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (a, b, a, b, cv))

    l3 = [
        '\\True Cạnh $AB // CD$, cạnh $AD // BC$ và $\\widehat{C} = %s^\\circ$' % (alpha),
        'Góc $\\widehat{B}$ bằng góc $\\widehat{A}$ và bằng $%s^\\circ$' % (alpha)
    ]
    lg3 = ('Trong hình bình hành $ABCD$, các cạnh đối song song và các góc đối bằng nhau nên $\\widehat{C} = \\widehat{A} = %s^\\circ$ (góc đối nhau, không phải hai góc kề $\\widehat{B}$ và $\\widehat{A}$).' % (alpha))

    l4 = [
        '\\True Tổng độ dài $IA + IB + IC + ID$ bằng $%s\\text{ cm}$' % (2 * m + 2 * n),
        'Hai đường chéo $AC$ và $BD$ có độ dài bằng nhau'
    ]
    lg4 = ('Tổng độ dài bốn nửa đường chéo là $IA + IC + IB + ID = AC + BD = %s + %s = %s\\text{ (cm)}$. Còn $AC = %s\\text{ cm} \\neq %s\\text{ cm} = BD$.' % (2 * m, 2 * n, 2 * m + 2 * n, 2 * m, 2 * n))

    while True:
        a1 = random.choice(l1)
        a2 = random.choice(l2)
        a3 = random.choice(l3)
        a4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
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
