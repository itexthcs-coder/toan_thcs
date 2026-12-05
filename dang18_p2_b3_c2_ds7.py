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

def bt_dang18_p2_b3_c2_ds7(self):
    # Dạng 18: Ứng dụng thực tế - Đo đạc địa hình và tính quãng đường trong công viên
    k = random.choice([15, 20, 25, 30])
    area_sq = 2 * k * k
    diag_len = 2 * k
    price_k = random.choice([400, 450, 500])
    cost_total = diag_len * price_k
    cost_str = "{:,}".format(cost_total * 1000).replace(",", ".")
    price_str = "{:,}".format(price_k * 1000).replace(",", ".")

    two_sides = Decimal(str(2 * math.sqrt(area_sq)))
    diff_dec = (two_sides - Decimal(diag_len)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

    def fmt(val):
        return str(val).replace(".", ",")

    tikz_code = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (3,0);
    \\coordinate (C) at (3,3);
    \\coordinate (D) at (0,3);
    \\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
    \\draw[line width=1pt, dashed] (A)--(C);
    \\fill (A) circle (1pt) node[below left] {$A$};
    \\fill (B) circle (1pt) node[below right] {$B$};
    \\fill (C) circle (1pt) node[above right] {$C$};
    \\fill (D) circle (1pt) node[above left] {$D$};
\\end{tikzpicture}
\\end{center}"""

    noidungcauhoi = ("""Một khu công viên có dạng hình vuông $ABCD$ diện tích $%s\\text{ m}^2$. Ban quản lí dự định làm một lối đi thẳng lát đá nối hai góc đối diện $A$ và $C$ (đường chéo) của công viên, mỗi mét dài lối đi chi phí hết $%s$ đồng. Xét tính đúng sai của các khẳng định sau:%s""" % (area_sq, price_str, tikz_code))

    nb_da_1_d = "\\True Độ dài cạnh của khu công viên hình vuông là $\\sqrt{%s}\\text{ m}$" % (area_sq)
    nb_da_1_s = "Độ dài cạnh của khu công viên hình vuông là $%s\\text{ m}$" % (area_sq // 4)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Diện tích hình vuông bằng bình phương độ dài cạnh nên độ dài cạnh khu công viên là $\\sqrt{%s}\\text{ m}$.""" % (area_sq))

    th_da_1_d = "\\True Độ dài lối đi lát đá chính xác bằng $%s\\text{ m}$" % (diag_len)
    th_da_1_s = "Độ dài lối đi lát đá là một số vô tỉ"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Áp dụng công thức đường chéo hình vuông có cạnh $a = \\sqrt{%s}$, độ dài lối đi là $\\sqrt{a^2 + a^2} = \\sqrt{%s + %s} = \\sqrt{%s} = %s\\text{ m}$.""" % (area_sq, area_sq, area_sq, 2*area_sq, diag_len))

    vd_da_1_d = "\\True Tổng chi phí làm lối đi lát đá là $%s$ đồng" % (cost_str)
    vd_da_1_s = "Tổng chi phí làm lối đi lát đá vượt quá $%s$ đồng" % (cost_str)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Tổng chi phí làm lối đi dài $%s\\text{ m}$ là: $%s \\cdot %s = %s$ đồng.""" % (diag_len, diag_len, price_str, cost_str))

    vdc_da_1_d = "\\True Nếu người đi bộ đi theo hai cạnh $AB$ và $BC$ thay vì đi theo lối đi chéo $AC$ thì quãng đường dài hơn khoảng $%s\\text{ m}$ (làm tròn đến hàng phần mười)" % (fmt(diff_dec))
    vdc_da_1_s = "Nếu người đi bộ đi theo hai cạnh $AB$ và $BC$ thay vì đi theo lối đi chéo $AC$ thì quãng đường dài hơn khoảng $%s\\text{ m}$" % (fmt(diff_dec + Decimal("2.5")))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Quãng đường đi theo hai cạnh $AB + BC = 2\\sqrt{%s} \\approx %s\\text{ m}$. Quãng đường này dài hơn lối đi chéo $AC$ một khoảng là: $%s - %s \\approx %s\\text{ m}$.""" % (area_sq, fmt(two_sides.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), fmt(two_sides.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), diag_len, fmt(diff_dec)))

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
