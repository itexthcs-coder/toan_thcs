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

def bt_dang1_p2_b2_c4_hh7(self):
    # Dạng 1: Khai thác kí hiệu hai tam giác bằng nhau
    while True:
        a = random.randint(4, 10)
        b = random.randint(5, 12)
        c = random.randint(4, 11)
        if a + b > c and a + c > b and b + c > a and len({a, b, c}) == 3:
            break
    while True:
        goc_P = random.randint(35, 75)
        goc_K = random.randint(40, 80)
        goc_M = 180 - goc_P - goc_K
        if 30 <= goc_M <= 95 and len({goc_P, goc_K, goc_M}) == 3:
            break
    chu_vi = a + b + c
    b_sai = b if b != a else a + 2

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (M) at (1.2,2.4);\n"
        "\\coordinate (N) at (0,0);\n"
        "\\coordinate (P) at (3.6,0);\n"
        "\\coordinate (H) at (5.8,2.4);\n"
        "\\coordinate (K) at (4.6,0);\n"
        "\\coordinate (I) at (8.2,0);\n"
        "\\draw[line width=1pt] (M)--(N)--(P)--cycle (H)--(K)--(I)--cycle;\n"
        "\\fill (M) circle (1pt) node[above] {$M$};\n"
        "\\fill (N) circle (1pt) node[below left] {$N$};\n"
        "\\fill (P) circle (1pt) node[below right] {$P$};\n"
        "\\fill (H) circle (1pt) node[above] {$H$};\n"
        "\\fill (K) circle (1pt) node[below left] {$K$};\n"
        "\\fill (I) circle (1pt) node[below right] {$I$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho hai tam giác $MNP$ và $IKH$ thỏa mãn $\\Delta MNP = \\Delta HKI$. Biết $MN = %s\\text{ cm}$, $NP = %s\\text{ cm}$, $\\widehat{P} = %s^\\circ$ và $\\widehat{K} = %s^\\circ$. %s"
        % (a, b, goc_P, goc_K, tikz)
    )

    # Ý a (Nhận biết)
    nb_da_1_d = "\\True Cạnh tương ứng với cạnh $MP$ là cạnh $HI$"
    nb_da_1_s = "Cạnh tương ứng với cạnh $MP$ là cạnh $HK$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = "Vì $\\Delta MNP = \\Delta HKI$ nên đỉnh $M$ tương ứng với đỉnh $H$, đỉnh $P$ tương ứng với đỉnh $I$. Do đó cạnh tương ứng với cạnh $MP$ là cạnh $HI$."

    # Ý b (Thông hiểu)
    th_da_1_d = "\\True Độ dài cạnh $HK$ bằng $%s\\text{ cm}$" % a
    th_da_1_s = "Độ dài cạnh $HK$ bằng $%s\\text{ cm}$" % b_sai
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = "Vì $\\Delta MNP = \\Delta HKI$ nên hai cạnh tương ứng bằng nhau: $HK = MN = %s\\text{ cm}$." % a

    # Ý c (Vận dụng)
    vd_da_1_d = "\\True Số đo góc $M$ bằng $%s^\\circ$" % goc_M
    vd_da_1_s = "Số đo góc $M$ bằng $%s^\\circ$" % (goc_M + 10)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        "Vì $\\Delta MNP = \\Delta HKI$ nên $\\widehat{N} = \\widehat{K} = %s^\\circ$.\\\\ "
        "Xét $\\Delta MNP$ có $\\widehat{M} + \\widehat{N} + \\widehat{P} = 180^\\circ$ (tổng ba góc trong một tam giác).\\\\ "
        "Suy ra $\\widehat{M} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$."
        % (goc_K, goc_K, goc_P, goc_M)
    )

    # Ý d (Vận dụng cao)
    vdc_da_1_d = "\\True Chu vi của tam giác $IKH$ bằng $%s\\text{ cm}$ nếu biết $HI = %s\\text{ cm}$" % (chu_vi, c)
    vdc_da_1_s = "Chu vi của tam giác $IKH$ bằng $%s\\text{ cm}$ nếu biết $HI = %s\\text{ cm}$" % (chu_vi + 3, c)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì $\\Delta MNP = \\Delta HKI$ nên $HK = MN = %s\\text{ cm}$ và $KI = NP = %s\\text{ cm}$.\\\\ "
        "Khi $HI = %s\\text{ cm}$, chu vi tam giác $IKH$ là $HK + KI + HI = %s + %s + %s = %s\\text{ cm}$."
        % (a, b, c, a, b, c, chu_vi)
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

    list_nb_1 = [nb_da_1]
    list_nb_2 = [loigiai_nb_1]
    list_th_1 = [th_da_1]
    list_th_2 = [loigiai_th_1]
    list_vd_1 = [vd_da_1]
    list_vd_2 = [loigiai_vd_1]
    list_vdc_1 = [vdc_da_1]
    list_vdc_2 = [loigiai_vdc_1]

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
