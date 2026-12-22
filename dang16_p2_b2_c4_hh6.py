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

def bt_dang16_p2_b2_c4_hh6(self):
    a = random.choice([40, 50, 60])
    cv_1_thang = 5 * a
    cv_ban_ngoai = 12 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-2,0)--(-1.5,0.866)--(-1,0.866)--(1,0.866)--(1.5,0.866)--(2,0)--(1.5,-0.866)--(-1.5,-0.866)--cycle;\n'
        '\\draw[line width=1pt] (-2,0)--(-0.5,0)--(0.5,0)--(2,0);\n'
        '\\draw[line width=1pt] (-1,0.866)--(-0.5,0)--(-1,-0.866);\n'
        '\\draw[line width=1pt] (1,0.866)--(0.5,0)--(1,-0.866);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một chiếc "bàn làm việc đa năng" được ghép sát bởi $6$ mặt bàn hình thang cân giống nhau, mỗi hình thang cân có đáy nhỏ và cạnh bên đều bằng $%s\\text{ cm}$, đáy lớn bằng $%s\\text{ cm}$ (như hình vẽ Bài tập 4.15). Xét tính đúng, sai của các khẳng định sau:\n%s' % (a, 2 * a, tikz))

    l1 = [
        '\\True Chu vi của một chiếc bàn nhỏ hình thang cân đơn lẻ bằng $%s\\text{ cm}$' % (cv_1_thang),
        'Chu vi của một chiếc bàn nhỏ hình thang cân đơn lẻ bằng $%s\\text{ cm}$' % (4 * a)
    ]
    lg1 = ('Chu vi một hình thang cân nhỏ là $%s + %s + %s + %s = %s\\text{ (cm)}$.' % (a, 2 * a, a, a, cv_1_thang))

    l2 = [
        '\\True Hai mặt bàn hình thang cân ở bên trái (và hai mặt bên phải) khi ghép sát đáy lớn vào nhau tạo thành một hình lục giác đều cạnh $%s\\text{ cm}$' % (a),
        'Khi ghép $2$ mặt bàn hình thang cân sát đáy lớn vào nhau thì tạo thành một hình vuông'
    ]
    lg2 = ('Hai hình thang cân có đáy lớn $%s\\text{ cm}$ và ba cạnh còn lại đều bằng $%s\\text{ cm}$ ghép dọc đáy lớn sẽ tạo thành hình lục giác đều cạnh $%s\\text{ cm}$.' % (2 * a, a, a))

    l3 = [
        '\\True Tổng chiều dài đường viền ngoài cùng bao quanh toàn bộ mặt bàn đa năng là $%s\\text{ cm}$' % (cv_ban_ngoai),
        'Tổng chiều dài đường viền ngoài cùng bao quanh mặt bàn đa năng là $%s\\text{ cm}$' % (14 * a)
    ]
    lg3 = ('Đường viền ngoài cùng gồm $4$ cạnh lục giác bên trái ($4 \\cdot %s$), $4$ cạnh lục giác bên phải ($4 \\cdot %s$), cạnh đáy lớn phía trên ($2 \\cdot %s$) và cạnh đáy lớn phía dưới ($2 \\cdot %s$), tổng cộng là $12 \\cdot %s = %s\\text{ (cm)}$.' % (a, a, a, a, a, cv_ban_ngoai))

    l4 = [
        '\\True Mỗi hình thang cân nhỏ này được tạo bởi $3$ tam giác đều cạnh $%s\\text{ cm}$, nên toàn bộ mặt bàn đa năng tương đương diện tích của $18$ tam giác đều cạnh $%s\\text{ cm}$' % (a, a),
        'Mỗi hình thang cân nhỏ chỉ chứa đúng $2$ tam giác đều cạnh $%s\\text{ cm}$' % (a)
    ]
    lg4 = ('Một nửa lục giác đều gồm $3$ tam giác đều, nên $6$ hình thang cân ghép thành mặt bàn tương đương $6 \\cdot 3 = 18$ tam giác đều cạnh $%s\\text{ cm}$.' % (a))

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
