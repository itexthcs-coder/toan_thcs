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

def bt_dang13_p2_b2_c4_hh6(self):
    b = random.randint(4, 10)
    d = random.randint(2, 6)
    a = b + d
    cv = 2 * (a + b)
    nua_cv = a + b
    dt_hcn = a * b

    noidungcauhoi = ('Một hình chữ nhật và một hình bình hành có cùng chu vi bằng $%s\\text{ cm}$. Biết cạnh dài hơn cạnh ngắn của cả hai hình là $%s\\text{ cm}$. Xét tính đúng, sai của các khẳng định sau:' % (cv, d))

    l1 = [
        '\\True Nửa chu vi (tổng độ dài hai cạnh kề) của mỗi hình là $%s\\text{ cm}$' % (nua_cv),
        'Nửa chu vi của mỗi hình là $%s\\text{ cm}$' % (cv)
    ]
    lg1 = ('Nửa chu vi của mỗi hình là $%s : 2 = %s\\text{ (cm)}$.' % (cv, nua_cv))

    l2 = [
        '\\True Độ dài hai cạnh kề của mỗi hình là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (a, b),
        'Độ dài hai cạnh kề của mỗi hình là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (a + 1, b - 1)
    ]
    lg2 = ('Áp dụng công thức tìm hai số khi biết tổng $%s$ và hiệu $%s$: cạnh dài là $(%s + %s) : 2 = %s\\text{ (cm)}$, cạnh ngắn là $%s - %s = %s\\text{ (cm)}$.' % (nua_cv, d, nua_cv, d, a, a, d, b))

    l3 = [
        '\\True Diện tích của hình chữ nhật nói trên bằng $%s\\text{ cm}^2$' % (dt_hcn),
        'Diện tích của hình chữ nhật nói trên bằng $%s\\text{ cm}^2$' % (a * a)
    ]
    lg3 = ('Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (a, b, dt_hcn))

    l4 = [
        '\\True Một hình thoi có cùng chu vi $%s\\text{ cm}$ với hai hình trên sẽ có cạnh bằng $%s\\text{ cm}$' % (cv, cv // 4) if cv % 4 == 0 else '\\True Tổng độ dài hai cạnh đối dài hơn trong hình bình hành bằng $%s\\text{ cm}$' % (2 * a),
        'Một hình thoi có cùng chu vi $%s\\text{ cm}$ sẽ có cạnh bằng $%s\\text{ cm}$' % (cv, nua_cv)
    ]
    lg4 = (
        ('Hình thoi chu vi $%s\\text{ cm}$ có cạnh là $%s : 4 = %s\\text{ (cm)}$.' % (cv, cv, cv // 4)) if cv % 4 == 0
        else ('Hai cạnh đối dài hơn của hình bình hành đều bằng $%s\\text{ cm}$ nên tổng của chúng là $%s + %s = %s\\text{ (cm)}$.' % (a, a, a, 2 * a))
    )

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
