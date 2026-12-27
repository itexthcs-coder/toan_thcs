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

def bt_dang7_p2_b2_c5_hh6(self):
    # Dạng 7: Đánh giá tính đối xứng tâm và trục đối xứng của tập chữ cái in hoa & dãy chữ cái
    ca_hai_pool = ['H', 'I', 'O', 'X']
    chi_tam_pool = ['N', 'S', 'Z']
    chi_truc_pool = ['A', 'M', 'T', 'E', 'K']
    khong_pool = ['F', 'G', 'L', 'P']

    c_ca1, c_ca2 = random.sample(ca_hai_pool, 2)
    c_tam = random.choice(chi_tam_pool)
    c_truc = random.choice(chi_truc_pool)
    c_ko = random.choice(khong_pool)

    bo = [c_ca1, c_ca2, c_tam, c_truc, c_ko]
    random.shuffle(bo)
    day_chu = ', '.join(['$%s$' % c for c in bo])
    chuoi_tam = '%s%s%s' % (c_tam, c_ca1, c_tam)  # vd: NHN, SHS, ZOZ

    noidungcauhoi = (
        'Cho bộ $5$ chữ cái in hoa viết theo nét cân đối đều nhau gồm: %s. Xét tính đúng, sai của các khẳng định sau:'
        % (day_chu)
    )

    l1 = [
        ('\\True Trong bộ trên có đúng $3$ chữ cái có tâm đối xứng là $%s, %s$ và $%s$' % (c_ca1, c_ca2, c_tam),
         'Đúng. Ba chữ cái $%s, %s, %s$ đều có tâm đối xứng; còn $%s$ chỉ có trục đối xứng và $%s$ không có tâm lẫn trục đối xứng.' % (c_ca1, c_ca2, c_tam, c_truc, c_ko)),
        ('Trong bộ trên chỉ có $2$ chữ cái có tâm đối xứng',
         'Sai. Ngoài $%s$ và $%s$, chữ cái $%s$ cũng là hình có tâm đối xứng, nên có tất cả $3$ chữ cái có tâm đối xứng.' % (c_ca1, c_ca2, c_tam))
    ]
    l2 = [
        ('\\True Chữ cái $%s$ có tâm đối xứng nhưng không có trục đối xứng' % (c_tam),
         'Đúng. Chữ cái $%s$ chồng khít lên chính nó khi quay nửa vòng quanh điểm giữa, nhưng không có đường thẳng nào chia đôi chữ để gấp chồng khít.' % (c_tam)),
        ('Chữ cái $%s$ vừa có tâm đối xứng vừa có trục đối xứng' % (c_truc),
         'Sai. Chữ cái $%s$ có trục đối xứng nhưng không có tâm đối xứng.' % (c_truc))
    ]
    l3 = [
        ('\\True Các chữ cái $%s$ và $%s$ đều có cả tâm đối xứng lẫn trục đối xứng' % (c_ca1, c_ca2),
         'Đúng. Hai chữ cái $%s$ và $%s$ đều có trục đối xứng và có tâm đối xứng tại chính giữa.' % (c_ca1, c_ca2)),
        ('Chữ cái $%s$ không có trục đối xứng nhưng có tâm đối xứng' % (c_ko),
         'Sai. Chữ cái $%s$ không có cả trục đối xứng lẫn tâm đối xứng.' % (c_ko))
    ]
    l4 = [
        ('\\True Dãy $3$ chữ cái $\\text{%s}$ (xem là một hình phẳng) có tâm đối xứng là tâm của chữ $%s$ ở chính giữa' % (chuoi_tam, c_ca1),
         'Đúng. Khi quay dãy $\\text{%s}$ một nửa vòng quanh tâm chữ $%s$, chữ $%s$ bên trái chuyển sang chồng khít lên chữ $%s$ bên phải và chữ $%s$ ở giữa chồng khít lên chính nó.' % (chuoi_tam, c_ca1, c_tam, c_tam, c_ca1)),
        ('Dãy $3$ chữ cái $\\text{%s}$ có một trục đối xứng thẳng đứng đi qua giữa chữ $%s$' % (chuoi_tam, c_ca1),
         'Sai. Do hai chữ $%s$ ở hai đầu không có trục đối xứng và khi gấp dọc hai nét nghiêng bị đảo ngược nên $\\text{%s}$ không có trục đối xứng.' % (c_tam, chuoi_tam))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
