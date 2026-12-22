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

def bt_dang16_p2_b1_c4_hh6(self):
    a = random.choice([6, 8, 10, 12])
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
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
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
    noidungcauhoi = ('Mặt trên của một cái bánh có dạng hình lục giác đều $ABCDEF$ cạnh $%s\\text{ cm}$ với tâm $O$ (như hình vẽ). Người ta muốn cắt bánh thành các phần bằng nhau để chia đều cho các bạn. Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, tikz))

    l1 = [
        '\\True Cắt dọc theo ba đường chéo chính $AD, BE, CF$ thì mặt bánh được chia đều thành $6$ phần có dạng hình tam giác đều bằng nhau cho $6$ bạn',
        'Cắt dọc theo ba đường chéo chính $AD, BE, CF$ chỉ chia được mặt bánh thành $3$ phần bằng nhau'
    ]
    lg1 = ('Ba đường chéo chính $AD, BE, CF$ chia hình lục giác đều thành $6$ hình tam giác đều giống hệt nhau cạnh $%s\\text{ cm}$, đủ chia đều cho $6$ bạn.' % (a))

    l2 = [
        '\\True Để chia đều cho $12$ bạn, ta cắt theo $3$ đường chéo chính được $6$ phần bằng nhau rồi cắt đôi mỗi phần tam giác đều đó từ đỉnh $O$ xuống trung điểm cạnh đối diện',
        'Không thể cắt chiếc bánh hình lục giác đều thành $12$ phần có diện tích bằng nhau'
    ]
    lg2 = ('Mỗi phần tam giác đều được chia đôi bởi đoạn nối từ $O$ đến trung điểm cạnh lục giác tạo thành $2$ phần bằng nhau, do đó $6$ tam giác đều cho $12$ phần bằng nhau.')

    l3 = [
        '\\True Để chia đều cho $4$ bạn, có thể cắt mặt bánh thành $12$ phần bằng nhau như trên rồi chia cho mỗi bạn $3$ phần (hoặc kẻ đường nối $O$ chia đều $4$ góc $90^\\circ$ quanh $O$)',
        'Chỉ cần cắt theo hai đường chéo chính $AD$ và $BE$ là mặt bánh đã được chia thành $4$ phần có diện tích bằng nhau'
    ]
    lg3 = ('Nếu chỉ cắt theo hai đường chéo chính $AD$ và $BE$ thì hai phần chứa $2$ tam giác đều và hai phần chỉ chứa $1$ tam giác đều nên không bằng nhau. Cách đúng là chia thành $12$ phần bằng nhau rồi lấy mỗi bạn $3$ phần (hoặc chia tại $O$ bốn góc $90^\\circ$).')

    l4 = [
        '\\True Chu vi viền xung quanh mặt trên của cái bánh là $%s\\text{ cm}$' % (6 * a),
        'Chu vi viền xung quanh mặt trên của cái bánh là $%s\\text{ cm}$' % (3 * a)
    ]
    lg4 = ('Mặt bánh hình lục giác đều cạnh $%s\\text{ cm}$ có chu vi là $6 \\cdot %s = %s\\text{ (cm)}$.' % (a, a, 6 * a))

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
