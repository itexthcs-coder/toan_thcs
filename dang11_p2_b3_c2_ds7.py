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

def bt_dang11_p2_b3_c2_ds7(self):
    # Dạng 11: Làm tròn số thực theo độ chính xác cho trước
    irr_cases = [
        ("\\sqrt{2}", Decimal("1.41421356")),
        ("\\sqrt{3}", Decimal("1.73205081")),
        ("\\sqrt{6}", Decimal("2.44948974")),
        ("\\sqrt{7}", Decimal("2.64575131")),
        ("\\sqrt{8}", Decimal("2.82842712"))
    ]
    pi_val = Decimal("3.14159265")
    s_tex, s_val = random.choice(irr_cases)

    pi_005 = pi_val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    s_0001 = s_val.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    neg_s_05 = (-s_val).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    neg_s_wrong = neg_s_05 - Decimal("0.1")
    pi_05 = pi_val.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    s_05 = s_val.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    sum_05 = pi_05 + s_05

    def fmt(val):
        return str(val).replace(".", ",")

    noidungcauhoi = ("""Sử dụng máy tính cầm tay ta có $\\pi \\approx 3,14159265...$ và $%s \\approx %s...$. Xét tính đúng sai của các khẳng định sau:""" % (s_tex, fmt(s_val)))

    nb_da_1_d = "\\True Làm tròn số $\\pi$ với độ chính xác $0,005$ ta được kết quả là $%s$" % (fmt(pi_005))
    nb_da_1_s = "Làm tròn số $\\pi$ với độ chính xác $0,005$ ta được kết quả là $3,142$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Làm tròn với độ chính xác $0,005$ nghĩa là làm tròn đến hàng phần trăm. Chữ số hàng phần nghìn của $\\pi$ là $1 < 5$ nên giữ nguyên chữ số hàng phần trăm, ta được $%s$.""" % (fmt(pi_005)))

    th_da_1_d = "\\True Làm tròn số $%s$ đến hàng phần nghìn ta được kết quả là $%s$" % (s_tex, fmt(s_0001))
    th_da_1_s = "Làm tròn số $%s$ đến hàng phần nghìn ta được kết quả là $%s$" % (s_tex, fmt(s_0001 + Decimal("0.001")))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Chữ số hàng phần chục nghìn của $%s$ nhỏ hơn $5$ nên làm tròn đến hàng phần nghìn ta được $%s$.""" % (s_tex, fmt(s_0001)))

    vd_da_1_s = "\\True Làm tròn số $-%s$ với độ chính xác $0,05$ ta được kết quả là $%s$" % (s_tex, fmt(neg_s_wrong))
    vd_da_1_d = "Làm tròn số $-%s$ với độ chính xác $0,05$ ta được kết quả là $%s$" % (s_tex, fmt(neg_s_05))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Làm tròn với độ chính xác $0,05$ là làm tròn đến hàng phần mười. Ta có $-%s \\approx -%s...$, chữ số hàng phần trăm nhỏ hơn $5$ nên làm tròn đến hàng phần mười được $%s$.""" % (s_tex, fmt(s_val), fmt(neg_s_05)))

    vdc_da_1_d = "\\True Tổng của số $\\pi$ (làm tròn với độ chính xác $0,05$) và số $%s$ (làm tròn với độ chính xác $0,05$) bằng $%s$" % (s_tex, fmt(sum_05))
    vdc_da_1_s = "Tổng của số $\\pi$ (làm tròn với độ chính xác $0,05$) và số $%s$ (làm tròn với độ chính xác $0,05$) bằng $%s$" % (s_tex, fmt(sum_05 + Decimal("0.1")))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Làm tròn với độ chính xác $0,05$ (tức đến hàng phần mười): $\\pi \\approx %s$ và $%s \\approx %s$. Tổng hai số nhận được là $%s + %s = %s$.""" % (fmt(pi_05), s_tex, fmt(s_05), fmt(pi_05), fmt(s_05), fmt(sum_05)))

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
