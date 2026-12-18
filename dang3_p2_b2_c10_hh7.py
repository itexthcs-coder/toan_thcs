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

def bt_dang3_p2_b2_c10_hh7(self):
    # Bộ tam giác cân chuẩn Pitago: nửa đáy 3k, đường cao đáy 4k, cạnh bên đáy 5k -> a=6k, ha=4k, b=5k
    k = random.randint(1, 3)
    a = 6 * k
    ha = 4 * k
    b = 5 * k
    h = random.randint(6, 15)
    C = a + 2 * b
    sxq = C * h
    s_day = (a * ha) // 2
    V = s_day * h
    noidungcauhoi = ('Cho hình lăng trụ đứng tam giác có chiều cao $%s\\text{ cm}$, mặt đáy là tam giác cân có cạnh đáy dài $%s\\text{ cm}$, hai cạnh bên mỗi cạnh dài $%s\\text{ cm}$ và đường cao ứng với cạnh đáy dài $%s\\text{ cm}$.' % (str(h), str(a), str(b), str(ha)))
    list_1 = ['\\True Chu vi một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(C), 'Chu vi một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}$' % str(a + b)]
    lg_1 = 'Chu vi mặt đáy tam giác cân là $%s + %s + %s = %s\\text{ cm}$.' % (str(a), str(b), str(b), str(C))

    list_2 = ['\\True Diện tích xung quanh của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str(sxq), 'Diện tích xung quanh của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str(2 * b * h)]
    lg_2 = 'Diện tích xung quanh là $S_{\\text{xq}} = %s \\cdot %s = %s\\text{ cm}^2$.' % (str(C), str(h), str(sxq))

    list_3 = ['\\True Diện tích một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str(s_day), 'Diện tích một mặt đáy của hình lăng trụ đứng bằng $%s\\text{ cm}^2$' % str(a * ha)]
    lg_3 = 'Diện tích một đáy là $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(ha), str(s_day))

    list_4 = ['\\True Thể tích của hình lăng trụ đứng bằng $%s\\text{ cm}^3$' % str(V), 'Thể tích của hình lăng trụ đứng bằng $%s\\text{ cm}^3$' % str(sxq * ha)]
    lg_4 = 'Thể tích hình lăng trụ đứng là $V = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ cm}^3$.' % (str(s_day), str(h), str(V))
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
