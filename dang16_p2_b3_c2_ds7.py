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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang16_p2_b3_c2_ds7(self):
    # Dạng 16: Ứng dụng thực tế - Thiết kế khung tranh mỹ thuật
    triples = [
        (40, 30, 50, 35, 2450),
        (24, 18, 30, 20, 800),
        (16, 12, 20, 14, 392)
    ]
    L, W, D_rect, S_sq, D_sq_val = random.choice(triples)
    d_sq_dec = Decimal(str(math.sqrt(D_sq_val))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    total_dec = Decimal(D_rect) + d_sq_dec

    def fmt(val):
        return str(val).replace(".", ",")

    tikz_code = """\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[line width=1pt] (0,0) rectangle (3.2,2.4);
    \\draw[line width=1pt, dashed] (0,0) -- (3.2,2.4);
    \\node[below] at (1.6,0) {$%s\\text{ cm}$};
    \\node[left] at (0,1.2) {$%s\\text{ cm}$};
    \\draw[line width=1pt] (4.5,0) rectangle (7.3,2.8);
    \\draw[line width=1pt, dashed] (4.5,0) -- (7.3,2.8);
    \\node[below] at (5.9,0) {$%s\\text{ cm}$};
    \\node[right] at (7.3,1.4) {$%s\\text{ cm}$};
\\end{tikzpicture}
\\end{center}""" % (L, W, S_sq, S_sq)

    noidungcauhoi = ("""Một nghệ nhân làm khung tranh gỗ cần cắt một thanh nẹp chéo cho một khung ảnh hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$, và một thanh nẹp chéo cho một khung ảnh hình vuông có cạnh $%s\\text{ cm}$. Biết đường chéo của hình chữ nhật có kích thước $a \\times b$ bằng $\\sqrt{a^2 + b^2}$. Xét tính đúng sai của các khẳng định sau:%s""" % (L, W, S_sq, tikz_code))

    nb_da_1_d = "\\True Độ dài đường chéo của khung ảnh hình chữ nhật là $%s\\text{ cm}$ (là một số hữu tỉ)" % (D_rect)
    nb_da_1_s = "Độ dài đường chéo của khung ảnh hình chữ nhật là $%s\\text{ cm}$" % (L + W)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Độ dài đường chéo của khung ảnh hình chữ nhật là $\\sqrt{%s^2 + %s^2} = \\sqrt{%s + %s} = \\sqrt{%s} = %s\\text{ cm}$ (là số hữu tỉ).""" % (L, W, L*L, W*W, D_rect**2, D_rect))

    th_da_1_d = "\\True Độ dài đường chéo của khung ảnh hình vuông là $\\sqrt{%s}\\text{ cm}$ (là một số vô tỉ)" % (D_sq_val)
    th_da_1_s = "Độ dài đường chéo của khung ảnh hình vuông là $%s\\text{ cm}$ (là một số hữu tỉ)" % (2 * S_sq)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Độ dài đường chéo của khung ảnh hình vuông cạnh $%s\\text{ cm}$ là $\\sqrt{%s^2 + %s^2} = \\sqrt{%s}\\text{ cm}$. Vì $%s$ không là số chính phương nên đây là một số vô tỉ.""" % (S_sq, S_sq, S_sq, D_sq_val, D_sq_val))

    vd_da_1_s = "\\True Thanh nẹp chéo của khung hình vuông dài hơn thanh nẹp chéo của khung hình chữ nhật"
    vd_da_1_d = "Thanh nẹp chéo của khung hình chữ nhật dài hơn thanh nẹp chéo của khung hình vuông"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Ta có $%s = \\sqrt{%s}$. Vì $%s > %s$ nên $\\sqrt{%s} > \\sqrt{%s}$, tức là thanh nẹp chéo của khung hình chữ nhật dài hơn thanh nẹp chéo của khung hình vuông.""" % (D_rect, D_rect**2, D_rect**2, D_sq_val, D_rect**2, D_sq_val))

    vdc_da_1_d = "\\True Làm tròn đến hàng phần mười, tổng độ dài hai thanh nẹp chéo trên bằng $%s\\text{ cm}$" % (fmt(total_dec))
    vdc_da_1_s = "Làm tròn đến hàng phần mười, tổng độ dài hai thanh nẹp chéo trên bằng $%s\\text{ cm}$" % (fmt(total_dec + Decimal("0.2")))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Sử dụng máy tính cầm tay ta có $\\sqrt{%s} \\approx %s\\text{ cm}$ (làm tròn đến hàng phần mười). Tổng độ dài hai thanh nẹp chéo là $%s + %s = %s\\text{ cm}$.""" % (D_sq_val, fmt(d_sq_dec), D_rect, fmt(d_sq_dec), fmt(total_dec)))

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ("\\begin{minipage}{\\textwidth} \n"
               "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
               "\\choiceTFn \n"
               "{" + str(shuffled_answers_nb[0]) + "}\n"
               "{" + str(shuffled_answers_th[0]) + "}\n"
               "{" + str(shuffled_answers_vd[0]) + "}\n"
               "{" + str(shuffled_answers_vdc[0]) + "}\n"
               "\\loigiai{ \n"
               "\\begin{enumEX}[a)]{1} \n"
               "\\item " + str(shuffled_solutions_nb[0]) + "\n"
               "\\item " + str(shuffled_solutions_th[0]) + "\n"
               "\\item " + str(shuffled_solutions_vd[0]) + "\n"
               "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
               "\\end{enumEX}} \n"
               "\\end{ex}\n \\end{minipage}\n\n")
    return content
