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

def bt_dang1_p2_b2_c10_hh7(self):
    a = random.randint(4, 7)
    b = random.randint(5, 8)
    c = random.randint(3, 6)
    d = random.randint(4, 7)
    h = random.randint(6, 12)
    s_ben = b * h
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (0,0.4);\n'
        '\\coordinate (N) at (1.6,0);\n'
        '\\coordinate (P) at (3.6,0.4);\n'
        '\\coordinate (Q) at (2.2,1.1);\n'
        '\\coordinate (M1) at (0,3.0);\n'
        '\\coordinate (N1) at (1.6,2.6);\n'
        '\\coordinate (P1) at (3.6,3.0);\n'
        '\\coordinate (Q1) at (2.2,3.7);\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(P1)--(Q1)--(M1)--cycle (M1)--(N1)--(P1) (N)--(N1);\n'
        '\\draw[line width=1pt, dashed] (M)--(Q) (Q)--(P) (Q)--(Q1);\n'
        '\\fill (M) circle (1pt) node[below left] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\fill (P) circle (1pt) node[below right] {$P$};\n'
        '\\fill (Q) circle (1pt) node[above left] {$Q$};\n'
        "\\fill (M1) circle (1pt) node[left] {$M'$};\n"
        "\\fill (N1) circle (1pt) node[above left] {$N'$};\n"
        "\\fill (P1) circle (1pt) node[right] {$P'$};\n"
        "\\fill (Q1) circle (1pt) node[above] {$Q'$};\n"
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ("Cho hình lăng trụ đứng tứ giác $MNPQ.M'N'P'Q'$ có các cạnh đáy $MN = %s\\text{ cm}$, $NP = %s\\text{ cm}$, $PQ = %s\\text{ cm}$, $QM = %s\\text{ cm}$ và cạnh bên $MM' = %s\\text{ cm}$ (như hình vẽ).\n%s" % (str(a), str(b), str(c), str(d), str(h), tikz_code))
    list_1 = ["\\True Hai mặt đáy $MNPQ$ và $M'N'P'Q'$ song song và bằng nhau", "Hai mặt đáy $MNPQ$ và $M'N'P'Q'$ vuông góc với nhau"]
    lg_1 = "Trong hình lăng trụ đứng tứ giác $MNPQ.M'N'P'Q'$, hai mặt đáy $MNPQ$ và $M'N'P'Q'$ là hai tứ giác song song và bằng nhau."

    list_2 = ["\\True Bốn cạnh bên $MM', NN', PP', QQ'$ song song và cùng bằng $%s\\text{ cm}$" % str(h), "Chiều cao của hình lăng trụ đứng bằng $%s\\text{ cm}$" % str(a)]
    lg_2 = "Bốn cạnh bên $MM', NN', PP', QQ'$ song song và bằng nhau, cùng bằng chiều cao $h = %s\\text{ cm}$." % str(h)

    list_3 = ["\\True Mặt bên $NPP'N'$ là hình chữ nhật có diện tích bằng $%s\\text{ cm}^2$" % str(s_ben), "Mặt $MNPQ$ là mặt bên hình chữ nhật có diện tích bằng $%s\\text{ cm}^2$" % str(a * b)]
    lg_3 = "Các mặt bên của hình lăng trụ đứng là các hình chữ nhật; mặt bên $NPP'N'$ có kích thước $NP = %s\\text{ cm}$ và $NN' = %s\\text{ cm}$ nên có diện tích $%s\\text{ cm}^2$." % (str(b), str(h), str(s_ben))

    list_4 = ["\\True Tổng độ dài bốn cạnh bên bằng $%s\\text{ cm}$" % str(4 * h), "Hình lăng trụ đứng tứ giác có $6$ cạnh bên"]
    lg_4 = "Hình lăng trụ đứng tứ giác có $4$ cạnh bên cùng dài $%s\\text{ cm}$, nên tổng độ dài bốn cạnh bên là $4 \\cdot %s = %s\\text{ cm}$." % (str(h), str(h), str(4 * h))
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
