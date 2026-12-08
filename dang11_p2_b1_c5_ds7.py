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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def bt_dang11_p2_b1_c5_ds7(self):
    # Dạng 11: Dãy số liệu chiều cao và quy đổi sang cỡ áo S, M, L
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        base = random.randint(150, 155)
        offsets = [0, 2, 5, 7, 10, 12]
        heights = [base + o for o in offsets]
        random.shuffle(heights)
        h_str = "; ".join(["$%s$" % h for h in heights])
        min_h = min(heights)
        max_h = max(heights)
        mean_h = sum(heights) // 6

        def get_size(h):
            if h <= base + 3:
                return "S"
            elif h <= base + 8:
                return "M"
            else:
                return "L"

        sizes = [get_size(h) for h in heights]
        sizes_str = "; ".join(sizes)

        noidungcauhoi = (
            "Cho dãy dữ liệu là số đo chiều cao (đơn vị: $\\text{cm}$) của một nhóm gồm $6$ học sinh: %s.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Học sinh} & HS $1$ & HS $2$ & HS $3$ & HS $4$ & HS $5$ & HS $6$ \\\\"
            "\\hline\n"
            "\\textbf{Chiều cao ($\\text{cm}$)} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các nhận định sau:"
            % (h_str, heights[0], heights[1], heights[2], heights[3], heights[4], heights[5])
        )

        nb_da_1_d = "\\True Dữ liệu thu được là dãy số liệu (dữ liệu định lượng)"
        nb_da_1_s = "Dữ liệu thu được là dữ liệu định tính vì chiều cao là đặc điểm hình thể của con người"
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Chiều cao được đo bằng đơn vị $\\text{cm}$ và biểu diễn bằng các con số đo lường cụ thể nên đây là dãy số liệu."

        th_da_1_d = "\\True Dãy dữ liệu này có thể sắp xếp theo thứ tự tăng dần bắt đầu từ $%s$ và kết thúc ở $%s$" % (min_h, max_h)
        th_da_1_s = "Dãy dữ liệu này có thể sắp xếp theo thứ tự tăng dần bắt đầu từ $%s$ và kết thúc ở $%s$" % (min_h, max_h - 2)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Giá trị nhỏ nhất của dãy là $%s$ và giá trị lớn nhất là $%s$ nên khi sắp xếp tăng dần sẽ bắt đầu từ $%s$ và kết thúc ở $%s$." % (min_h, max_h, min_h, max_h)

        vd_da_1_d = "\\True Trung bình cộng của dãy số liệu chiều cao ban đầu là $%s\\text{ cm}$" % mean_h
        vd_da_1_s = "Trung bình cộng của dãy số liệu chiều cao ban đầu là $%s\\text{ cm}$" % (mean_h + 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Trung bình cộng chiều cao của $6$ học sinh là $\\dfrac{%s + %s + %s + %s + %s + %s}{6} = \\dfrac{%s}{6} = %s\\text{ cm}$." % (
            heights[0], heights[1], heights[2], heights[3], heights[4], heights[5], sum(heights), mean_h
        )

        vdc_da_1_d = "\\True Nếu ghi lại dữ liệu này dưới dạng cỡ áo đồng phục tương ứng là %s thì dãy dữ liệu mới thuộc loại không là số, có thể sắp thứ tự" % sizes_str
        vdc_da_1_s = "Nếu ghi lại dữ liệu này dưới dạng cỡ áo đồng phục tương ứng là %s thì dãy dữ liệu mới thuộc loại không là số và không thể sắp thứ tự" % sizes_str
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Các ký hiệu cỡ áo $S, M, L$ là chữ cái (không là số) nhưng có thứ bậc kích cỡ tăng dần từ nhỏ đến lớn ($S < M < L$) nên có thể sắp thứ tự."

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

        combined_nb = list(zip(list_nb_1, list_nb_2))
        combined_th = list(zip(list_th_1, list_th_2))
        combined_vd = list(zip(list_vd_1, list_vd_2))
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))

        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)

        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

        content = (
            '\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(shuffled_answers_nb[0]) + '}\n' +
            '{' + str(shuffled_answers_th[0]) + '}\n' +
            '{' + str(shuffled_answers_vd[0]) + '}\n' +
            '{' + str(shuffled_answers_vdc[0]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
