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

def bt_dang7_p2_b1_c5_hh6(self):
    # Dạng 7: Đánh giá tính đối xứng của một tập hợp các chữ cái in hoa cân đối
    doc_pool = ['A', 'M', 'T', 'U', 'V', 'W', 'Y']
    ngang_pool = ['B', 'C', 'D', 'E']
    hai_pool = ['H', 'I', 'X']
    khong_pool = ['F', 'G', 'J', 'L', 'N', 'P', 'R', 'S', 'Z']

    c_doc1, c_doc2 = random.sample(doc_pool, 2)
    c_ngang = random.choice(ngang_pool)
    c_hai = random.choice(hai_pool)
    c_khong1, c_khong2 = random.sample(khong_pool, 2)

    bo = [c_doc1, c_doc2, c_ngang, c_hai, c_khong1, c_khong2]
    random.shuffle(bo)
    day_chu = ', '.join(['$%s$' % c for c in bo])
    tong_truc = 1 + 1 + 1 + 2 + 0 + 0  # = 5

    noidungcauhoi = (
        'Cho bộ $6$ chữ cái in hoa viết theo nét cân đối đều nhau gồm: %s. Xét tính đúng, sai của các khẳng định sau:'
        % (day_chu)
    )

    l1 = [
        ('\\True Trong bộ chữ trên có đúng $2$ chữ cái không có trục đối xứng là $%s$ và $%s$' % (c_khong1, c_khong2),
         'Đúng. Hai chữ cái $%s$ và $%s$ không có trục đối xứng; bốn chữ cái còn lại ($%s, %s, %s, %s$) đều có trục đối xứng.' % (c_khong1, c_khong2, c_doc1, c_doc2, c_ngang, c_hai)),
        ('Trong bộ chữ trên có $3$ chữ cái không có trục đối xứng',
         'Sai. Chỉ có $2$ chữ cái không có trục đối xứng là $%s$ và $%s$.' % (c_khong1, c_khong2))
    ]
    l2 = [
        ('\\True Chữ cái $%s$ có đúng $2$ trục đối xứng (một trục thẳng đứng và một trục nằm ngang)' % (c_hai),
         'Đúng. Chữ cái $%s$ vừa đối xứng qua trục thẳng đứng ở giữa vừa đối xứng qua trục nằm ngang ở giữa nên có $2$ trục đối xứng.' % (c_hai)),
        ('Chữ cái $%s$ và chữ cái $%s$ đều có đúng $2$ trục đối xứng' % (c_hai, c_doc1),
         'Sai. Chữ cái $%s$ có $2$ trục đối xứng, nhưng chữ cái $%s$ chỉ có $1$ trục đối xứng thẳng đứng.' % (c_hai, c_doc1))
    ]
    l3 = [
        ('\\True Hai chữ cái $%s$ và $%s$ đều có trục đối xứng thẳng đứng' % (c_doc1, c_doc2),
         'Đúng. Các chữ cái $%s$ và $%s$ đều có đúng $1$ trục đối xứng là đường thẳng thẳng đứng đi qua chính giữa.' % (c_doc1, c_doc2)),
        ('Chữ cái $%s$ có trục đối xứng thẳng đứng' % (c_ngang),
         'Sai. Chữ cái $%s$ chỉ có $1$ trục đối xứng nằm ngang, không có trục đối xứng thẳng đứng.' % (c_ngang))
    ]
    l4 = [
        ('\\True Tổng số trục đối xứng của cả $6$ chữ cái đã cho bằng $%s$' % (tong_truc),
         'Đúng. Số trục đối xứng tương ứng của $%s, %s, %s, %s, %s, %s$ lần lượt là $1, 1, 1, 2, 0, 0$. Tổng cộng bằng $1 + 1 + 1 + 2 + 0 + 0 = %s$.' % (c_doc1, c_doc2, c_ngang, c_hai, c_khong1, c_khong2, tong_truc)),
        ('Tổng số trục đối xứng của cả $6$ chữ cái đã cho bằng $4$',
         'Sai. Do chữ cái $%s$ có $2$ trục đối xứng, nên tổng số trục đối xứng là $1 + 1 + 1 + 2 = 5$.' % (c_hai))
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
