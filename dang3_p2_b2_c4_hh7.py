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

def bt_dang3_p2_b2_c4_hh7(self):
    # Dạng 3: Tìm điều kiện để hai tam giác bằng nhau theo trường hợp c.c.c
    while True:
        a = random.randint(5, 9)
        b = random.randint(6, 11)
        c = random.randint(5, 10)
        if a + b > c and a + c > b and b + c > a and len({a, b, c}) == 3:
            break
    goc_P = random.randint(55, 85)
    chu_vi = a + b + c
    c_sai = c + 1 if c + 1 < a + b else c - 1

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (P) at (1.0,2.2);\n"
        "\\coordinate (Q) at (0,0);\n"
        "\\coordinate (R) at (3.2,0);\n"
        "\\coordinate (X) at (5.5,2.2);\n"
        "\\coordinate (Y) at (4.5,0);\n"
        "\\coordinate (Z) at (7.7,0);\n"
        "\\draw[line width=1pt] (P)--(Q)--(R)--cycle (X)--(Y)--(Z)--cycle;\n"
        "\\fill (P) circle (1pt) node[above] {$P$};\n"
        "\\fill (Q) circle (1pt) node[below left] {$Q$};\n"
        "\\fill (R) circle (1pt) node[below right] {$R$};\n"
        "\\fill (X) circle (1pt) node[above] {$X$};\n"
        "\\fill (Y) circle (1pt) node[below left] {$Y$};\n"
        "\\fill (Z) circle (1pt) node[below right] {$Z$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho hai tam giác $PQR$ và $XYZ$ có $PQ = XY = %s\\text{ cm}$, $QR = YZ = %s\\text{ cm}$. %s"
        % (a, b, tikz)
    )

    nb_da_1_d = "\\True Nếu $PR = XZ = %s\\text{ cm}$ thì $\\Delta PQR = \\Delta XYZ$" % c
    nb_da_1_s = "Nếu $PR = %s\\text{ cm}$ và $XZ = %s\\text{ cm}$ thì $\\Delta PQR = \\Delta XYZ$" % (c, c_sai)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = "Nếu $PR = XZ = %s\\text{ cm}$ thì hai tam giác $PQR$ và $XYZ$ có ba cặp cạnh tương ứng bằng nhau ($PQ = XY$, $QR = YZ$, $PR = XZ$) nên $\\Delta PQR = \\Delta XYZ$ (c.c.c)." % c

    th_da_1_d = "\\True Nếu $PR \\neq XZ$ thì hai tam giác $PQR$ và $XYZ$ không thể bằng nhau theo thứ tự đỉnh trên"
    th_da_1_s = "Nếu $PR = %s\\text{ cm}$ và $XZ = %s\\text{ cm}$ thì hai tam giác vẫn bằng nhau" % (c, c_sai)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = "Hai tam giác bằng nhau thì các cạnh tương ứng phải bằng nhau, nên nếu $PR \\neq XZ$ thì $\\Delta PQR$ và $\\Delta XYZ$ không bằng nhau."

    vd_da_1_d = "\\True Khi $\\Delta PQR = \\Delta XYZ$, nếu $\\widehat{P} = %s^\\circ$ thì $\\widehat{X} = %s^\\circ$" % (goc_P, goc_P)
    vd_da_1_s = "Khi $\\Delta PQR = \\Delta XYZ$, nếu $\\widehat{P} = %s^\\circ$ thì $\\widehat{Y} = %s^\\circ$" % (goc_P, goc_P)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = "Khi $\\Delta PQR = \\Delta XYZ$, hai góc tương ứng bằng nhau nên $\\widehat{X} = \\widehat{P} = %s^\\circ$." % goc_P

    vdc_da_1_d = "\\True Nếu chu vi tam giác $PQR$ bằng $%s\\text{ cm}$ và chu vi tam giác $XYZ$ bằng $%s\\text{ cm}$ thì $\\Delta PQR = \\Delta XYZ$" % (chu_vi, chu_vi)
    vdc_da_1_s = "Nếu chu vi tam giác $PQR$ bằng $%s\\text{ cm}$ và chu vi tam giác $XYZ$ bằng $%s\\text{ cm}$ thì $\\Delta PQR = \\Delta XYZ$" % (chu_vi, chu_vi + 2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Chu vi tam giác $PQR$ bằng $%s\\text{ cm}$ nên $PR = %s - %s - %s = %s\\text{ cm}$.\\\\ "
        "Chu vi tam giác $XYZ$ bằng $%s\\text{ cm}$ nên $XZ = %s - %s - %s = %s\\text{ cm}$.\\\\ "
        "Suy ra $PR = XZ = %s\\text{ cm}$, do đó $\\Delta PQR = \\Delta XYZ$ (c.c.c)."
        % (chu_vi, chu_vi, a, b, c, chu_vi, chu_vi, a, b, c, c)
    )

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
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n"
        + str(noidungcauhoi) + "\n"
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
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
