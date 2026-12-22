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

def bt_dang15_p2_b2_c4_hh6(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, dotted] (0,0) grid (12,4);\n'
        '\\coordinate (Q) at (1,1); \\coordinate (P) at (5,1); \\coordinate (N) at (4,3); \\coordinate (M) at (2,3);\n'
        '\\draw[line width=1pt] (Q)--(P)--(N)--(M)--cycle;\n'
        '\\fill (Q) circle (1pt) node[below left] {$Q$}; \\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (N) circle (1pt) node[above right] {$N$}; \\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\coordinate (A) at (7,1); \\coordinate (B) at (10,1); \\coordinate (C) at (11,3); \\coordinate (D) at (8,3);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    a_o = random.choice([1, 2, 3])
    dt_o = a_o * a_o
    # MNPQ: 2x2 center (4 squares) + 2 right triangles (1x2 -> 1 square each) = 6 unit squares!
    # ABCD: 2x2? wait A(6,1), B(9,1) -> base=3, D(7,3), C(10,3) -> height=2 -> area = 3*2 = 6 unit squares!
    noidungcauhoi = ('Trên lưới ô vuông (cạnh mỗi ô vuông nhỏ bằng $%s\\text{ cm}$) vẽ hình thang cân $MNPQ$ và hình bình hành $ABCD$ như hình dưới đây. Xét tính đúng, sai của các khẳng định sau:\n%s' % (a_o, tikz))

    l1 = [
        '\\True Đáy lớn $QP$ của hình thang cân $MNPQ$ dài $%s\\text{ cm}$ và đáy nhỏ $MN$ dài $%s\\text{ cm}$' % (4 * a_o, 2 * a_o),
        'Đáy lớn $QP$ của hình thang cân $MNPQ$ dài $%s\\text{ cm}$' % (3 * a_o)
    ]
    lg1 = ('Đếm theo ô lưới: đáy lớn $QP$ dài $4$ ô ($%s\\text{ cm}$) và đáy nhỏ $MN$ dài $2$ ô ($%s\\text{ cm}$).' % (4 * a_o, 2 * a_o))

    l2 = [
        '\\True Hai cạnh $AB$ và $DC$ của hình bình hành $ABCD$ đều dài $%s\\text{ cm}$' % (3 * a_o),
        'Hai cạnh $AB$ và $DC$ của hình bình hành $ABCD$ dài $%s\\text{ cm}$' % (4 * a_o)
    ]
    lg2 = ('Đếm theo ô lưới: cạnh $AB$ và $DC$ đều chiếm $3$ cạnh ô vuông nên dài $3 \\cdot %s = %s\\text{ (cm)}$.' % (a_o, 3 * a_o))

    l3 = [
        '\\True Diện tích của hình thang cân $MNPQ$ bằng $%s$ ô vuông nhỏ (tức là $%s\\text{ cm}^2$)' % (6, 6 * dt_o),
        'Diện tích của hình thang cân $MNPQ$ bằng $%s$ ô vuông nhỏ' % (8)
    ]
    lg3 = ('Chia $MNPQ$ bởi hai đường thẳng đứng từ $M, N$ xuống $QP$: ở giữa là hình vuông $2 \\times 2$ ($4$ ô nhỏ), hai bên là hai nửa hình chữ nhật $1 \\times 2$ ghép lại được $2$ ô nhỏ nữa. Vậy diện tích là $4 + 2 = 6$ ô nhỏ ($%s\\text{ cm}^2$).' % (6 * dt_o))

    l4 = [
        '\\True Hình bình hành $ABCD$ và hình thang cân $MNPQ$ có diện tích bằng nhau và đều bằng $%s\\text{ cm}^2$' % (6 * dt_o),
        'Diện tích hình bình hành $ABCD$ lớn hơn diện tích hình thang cân $MNPQ$'
    ]
    lg4 = ('Cắt phần tam giác bên trái của hình bình hành $ABCD$ ghép sang bên phải, ta được hình chữ nhật kích thước $3 \\times 2 = 6$ ô nhỏ ($%s\\text{ cm}^2$), đúng bằng diện tích $MNPQ$.' % (6 * dt_o))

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
