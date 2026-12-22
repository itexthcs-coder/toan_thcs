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

def bt_dang4_p2_b1_c4_hh6(self):
    ten = random.choice(['ABC', 'MNP', 'DEF'])
    d1, d2, d3 = ten[0], ten[1], ten[2]
    a = random.randint(2, 7)

    noidungcauhoi = ('Xét quy trình vẽ tam giác đều $%s$ có cạnh bằng $%s\\text{ cm}$ bằng thước thẳng và ê ke (như hướng dẫn Thực hành 1 trong bài học). Đánh giá tính đúng, sai của các phát biểu sau:' % (ten, a))

    l1 = [
        '\\True Bước đầu tiên là dùng thước thẳng vẽ đoạn thẳng $%s%s = %s\\text{ cm}$' % (d1, d2, a),
        'Bước đầu tiên là dùng thước thẳng vẽ đoạn thẳng $%s%s = %s\\text{ cm}$' % (d1, d2, 2 * a)
    ]
    lg1 = ('Theo Bước 1, ta vẽ đoạn thẳng $%s%s$ có độ dài đúng bằng độ dài cạnh cần vẽ là $%s\\text{ cm}$.' % (d1, d2, a))

    l2 = [
        '\\True Dùng ê ke có góc $60^\\circ$ để vẽ góc $\\widehat{%s%sx} = 60^\\circ$ và góc $\\widehat{%s%sy} = 60^\\circ$' % (d2, d1, d1, d2),
        'Dùng ê ke vẽ hai góc vuông $\\widehat{%s%sx} = 90^\\circ$ và $\\widehat{%s%sy} = 90^\\circ$' % (d2, d1, d1, d2)
    ]
    lg2 = ('Mỗi góc của tam giác đều bằng $60^\\circ$ nên ở Bước 2 và Bước 3 ta dùng ê ke có góc $60^\\circ$ để vẽ $\\widehat{%s%sx} = 60^\\circ$ và $\\widehat{%s%sy} = 60^\\circ$.' % (d2, d1, d1, d2))

    l3 = [
        '\\True Tia $%sx$ và tia $%sy$ được vẽ nằm cùng phía đối với đường thẳng $%s%s$ để chúng cắt nhau tại điểm $%s$' % (d1, d2, d1, d2, d3),
        'Tia $%sx$ và tia $%sy$ được vẽ nằm ở hai phía khác nhau đối với đường thẳng $%s%s$ để chúng cắt nhau tại điểm $%s$' % (d1, d2, d1, d2, d3)
    ]
    lg3 = ('Để hai tia $%sx$ và $%sy$ cắt nhau tại đỉnh thứ ba $%s$, ta phải vẽ hai tia nằm cùng phía đối với đường thẳng $%s%s$.' % (d1, d2, d3, d1, d2))

    l4 = [
        '\\True Sau khi xác định giao điểm $%s$, kiểm tra lại ta luôn có $%s%s = %s%s = %s\\text{ cm}$ và $\\widehat{%s} = 60^\\circ$' % (d3, d1, d3, d2, d3, a, d3),
        'Sau khi xác định giao điểm $%s$, góc $\\widehat{%s}$ có số đo bằng $90^\\circ$' % (d3, d3)
    ]
    lg4 = ('Tam giác $%s$ vừa vẽ là tam giác đều cạnh $%s\\text{ cm}$ nên $%s%s = %s%s = %s%s = %s\\text{ cm}$ và ba góc $\\widehat{%s} = \\widehat{%s} = \\widehat{%s} = 60^\\circ$.' % (ten, a, d1, d2, d2, d3, d3, d1, a, d1, d2, d3))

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
