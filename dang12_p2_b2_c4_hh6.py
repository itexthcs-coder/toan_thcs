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

def bt_dang12_p2_b2_c4_hh6(self):
    # 3 hinh thoi noi tiep trong hcn (giong H. Van dung trang 86)
    w = random.choice([4, 6, 8, 10])
    d_ngang = random.choice([6, 8, 10, 12])
    L = 3 * d_ngang
    cv_hcn = 2 * (L + w)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,1.6);\n'
        '\\draw[line width=1pt] (0,0.8)--(1,1.6)--(2,0.8)--(1,0)--cycle;\n'
        '\\draw[line width=1pt] (2,0.8)--(3,1.6)--(4,0.8)--(3,0)--cycle;\n'
        '\\draw[line width=1pt] (4,0.8)--(5,1.6)--(6,0.8)--(5,0)--cycle;\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Vẽ $3$ hình thoi giống nhau nối tiếp nhau nằm khít bên trong một hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$ (như hình vẽ mục Vận dụng trong bài học). Xét tính đúng, sai của các khẳng định sau:\n%s' % (L, w, tikz))

    l1 = [
        '\\True Đường chéo nằm ngang của mỗi hình thoi có độ dài bằng $%s\\text{ cm}$' % (d_ngang),
        'Đường chéo nằm ngang của mỗi hình thoi có độ dài bằng $%s\\text{ cm}$' % (L)
    ]
    lg1 = ('Chiều dài hình chữ nhật bằng tổng độ dài $3$ đường chéo nằm ngang của $3$ hình thoi, nên mỗi đường chéo nằm ngang dài $%s : 3 = %s\\text{ (cm)}$.' % (L, d_ngang))

    l2 = [
        '\\True Đường chéo thẳng đứng của mỗi hình thoi có độ dài bằng chiều rộng hình chữ nhật là $%s\\text{ cm}$' % (w),
        'Đường chéo thẳng đứng của mỗi hình thoi dài hơn chiều rộng hình chữ nhật'
    ]
    lg2 = ('Mỗi hình thoi có hai đỉnh trên và dưới chạm vào hai cạnh dài của hình chữ nhật, nên đường chéo thẳng đứng bằng đúng chiều rộng $%s\\text{ cm}$.' % (w))

    l3 = [
        '\\True Hai đường chéo của mỗi hình thoi trong hình vẽ vuông góc với nhau và có một đường chéo song song với chiều dài hình chữ nhật',
        'Trong hình vẽ chỉ có tất cả $3$ hình thoi và các cạnh của chúng không song song từng cặp'
    ]
    lg3 = ('Theo tính chất hình thoi, hai đường chéo của mỗi hình thoi vuông góc với nhau và đường chéo nằm ngang song song với hai cạnh dài của hình chữ nhật.')

    l4 = [
        '\\True Chu vi của hình chữ nhật bao ngoài là $%s\\text{ cm}$ và diện tích là $%s\\text{ cm}^2$' % (cv_hcn, L * w),
        'Chu vi của hình chữ nhật bao ngoài là $%s\\text{ cm}$' % (L + w)
    ]
    lg4 = ('Chu vi hình chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$ và diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (L, w, cv_hcn, L, w, L * w))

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
