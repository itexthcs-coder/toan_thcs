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

def bt_dang17_p2_b1_c4_hh6(self):
    a = random.choice([40, 50, 60, 80, 100])
    tong_day = 6 * a
    dcc = 2 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.5);\n'
        '\\coordinate (B) at (60:1.5);\n'
        '\\coordinate (C) at (0:1.5);\n'
        '\\coordinate (D) at (-60:1.5);\n'
        '\\coordinate (E) at (-120:1.5);\n'
        '\\coordinate (F) at (180:1.5);\n'
        '\\draw[line width=1pt, dashed] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (O)--(A) (O)--(B) (O)--(C) (O)--(D) (O)--(E) (O)--(F);\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Sáu ngôi nhà ở vị trí sáu đỉnh $A, B, C, D, E, F$ của một khu đất hình lục giác đều có cạnh bằng $%s\\text{ m}$. Người ta đặt trạm biến áp tại điểm $O$ (giao điểm của ba đường chéo chính $AD, BE, CF$) để kéo dây điện trực tiếp về sáu ngôi nhà như hình vẽ. Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, tikz))

    l1 = [
        '\\True Khoảng cách từ trạm biến áp $O$ đến sáu ngôi nhà đều bằng nhau và bằng $%s\\text{ m}$' % (a),
        'Khoảng cách từ trạm biến áp $O$ đến mỗi ngôi nhà bằng $%s\\text{ m}$' % (dcc)
    ]
    lg1 = ('Vì hình lục giác đều $ABCDEF$ được ghép bởi $6$ tam giác đều cạnh $%s\\text{ m}$ chung đỉnh $O$ nên $OA = OB = OC = OD = OE = OF = %s\\text{ m}$.' % (a, a))

    l2 = [
        '\\True Tổng chiều dài đường dây điện kéo thẳng từ $O$ đến cả $6$ ngôi nhà là $%s\\text{ m}$' % (tong_day),
        'Tổng chiều dài đường dây điện kéo thẳng từ $O$ đến cả $6$ ngôi nhà là $%s\\text{ m}$' % (3 * a)
    ]
    lg2 = ('Mỗi dây dài $%s\\text{ m}$ nên tổng chiều dài dây điện kéo đến $6$ ngôi nhà là $6 \\cdot %s = %s\\text{ (m)}$.' % (a, a, tong_day))

    l3 = [
        '\\True Nếu đặt trạm biến áp tại đỉnh $A$ thì khoảng cách từ trạm đến nhà $B$ ($%s\\text{ m}$) và đến nhà $D$ ($%s\\text{ m}$) là không bằng nhau' % (a, dcc),
        'Nếu đặt trạm biến áp tại đỉnh $A$ thì khoảng cách từ trạm đến tất cả các ngôi nhà còn lại vẫn bằng nhau'
    ]
    lg3 = ('Tại đỉnh $A$, khoảng cách đến $B$ là $AB = %s\\text{ m}$ nhưng khoảng cách đến $D$ là đường chéo chính $AD = 2 \\cdot %s = %s\\text{ m}$, do đó phải đặt tại tâm $O$.' % (a, a, dcc))

    l4 = [
        '\\True Hai ngôi nhà $A$ và $D$ nằm đối diện qua trạm $O$ cách nhau $%s\\text{ m}$' % (dcc),
        'Hai ngôi nhà $A$ và $D$ cách nhau $%s\\text{ m}$' % (3 * a)
    ]
    lg4 = ('Đoạn $AD$ là đường chéo chính của hình lục giác đều nên $AD = OA + OD = %s + %s = %s\\text{ (m)}$.' % (a, a, dcc))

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
