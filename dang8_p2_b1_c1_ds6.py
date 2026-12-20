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

def bt_dang8_p2_b1_c1_ds6(self):
    vals = random.sample(range(1, 20), 7)
    a1, a2, c1, c2, b1, b2, out1 = vals
    A_set = sorted([a1, a2, c1, c2])
    B_set = sorted([c1, c2, b1, b2])
    both = sorted([c1, c2])
    only_A = sorted([a1, a2])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (1.6,1.1) ellipse (1.6 and 1.0);\n'
        '\\draw[line width=1pt] (3.4,1.1) ellipse (1.6 and 1.0);\n'
        '\\coordinate (A1) at (0.6,1.4);\n'
        '\\coordinate (A2) at (0.7,0.7);\n'
        '\\coordinate (C1) at (2.4,1.4);\n'
        '\\coordinate (C2) at (2.4,0.8);\n'
        '\\coordinate (B1) at (4.0,1.4);\n'
        '\\coordinate (B2) at (3.9,0.7);\n'
        '\\coordinate (O1) at (5.3,1.8);\n'
        '\\fill (A1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (A2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (C2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (B2) circle (1pt) node[right] {$%s$};\n'
        '\\fill (O1) circle (1pt) node[right] {$%s$};\n'
        '\\node[left] at (0,1.1) {$A$};\n'
        '\\node[right] at (5.0,1.1) {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(a1), str(a2), str(c1), str(c2), str(b1), str(b2), str(out1))
    )

    noidungcauhoi = ('Quan sát sơ đồ Ven biểu diễn hai tập hợp $A$ và $B$ dưới đây:\n%s' % tikz)

    list_nb_da_1 = [
        '\\True $%s \\notin A$ và $%s \\notin B$' % (out1, out1),
        '$%s \\in B$ nhưng $%s \\notin A$' % (out1, out1),
    ]
    loigiai_nb_1 = ('Số $%s$ nằm hoàn toàn bên ngoài cả hai đường cong kín $A$ và $B$ nên $%s \\notin A$ và $%s \\notin B$.' % (out1, out1, out1))

    list_th_da_1 = [
        '\\True Tập hợp $A = \\{%s\\}$ có $4$ phần tử' % ('; '.join(str(v) for v in A_set)),
        'Tập hợp $A = \\{%s\\}$ chỉ có $2$ phần tử' % ('; '.join(str(v) for v in only_A)),
    ]
    loigiai_th_1 = ('Tập hợp $A$ gồm tất cả các phần tử bên trong vòng kín $A$, kể cả phần chung với $B$, nên $A = \\{%s\\}$ gồm $4$ phần tử.' % ('; '.join(str(v) for v in A_set)))

    list_vd_da_1 = [
        '\\True Giao của hai tập hợp $A$ và $B$ là $A \\cap B = \\{%s\\}$' % ('; '.join(str(v) for v in both)),
        'Giao của hai tập hợp $A$ và $B$ là $\\{%s\\}$' % ('; '.join(str(v) for v in sorted(A_set + B_set))),
    ]
    loigiai_vd_1 = ('Phần tử chung nằm trong miền giao nhau của hai vòng $A$ và $B$ là $%s, %s$, do đó $A \\cap B = \\{%s\\}$.' % (both[0], both[1], '; '.join(str(v) for v in both)))

    list_vdc_da_1 = [
        '\\True Các phần tử thuộc $A$ nhưng không thuộc $B$ là $%s$ và $%s$' % (only_A[0], only_A[1]),
        'Số $%s$ thuộc $A$ nhưng không thuộc $B$' % c1,
    ]
    loigiai_vdc_1 = ('Trong hình vẽ, $%s$ và $%s$ thuộc vòng $A$ nhưng nằm ngoài vòng $B$, còn $%s$ thuộc cả hai tập hợp.' % (only_A[0], only_A[1], c1))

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
