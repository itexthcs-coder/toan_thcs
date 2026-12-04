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


def bt_dang14_p2_b3_c1_ds7(self):
    # Dạng 14: Tính kế thừa không dùng máy tính
    p, q = random.choice([(3, 4), (2, 3), (2, 5)])
    n = 5
    tu_5 = p ** 5
    mau_5 = q ** 5
    tu_6 = p ** 6
    mau_6 = q ** 6
    tu_4 = p ** 4
    mau_4 = q ** 4

    noidungcauhoi = ('''Biết rằng $\\left(\\dfrac{%s}{%s}\\right)^5 = \\dfrac{%s}{%s}$. Không dùng máy tính, xét tính đúng sai của các khẳng định sau:'''
                     % (p, q, tu_5, mau_5))

    # Mệnh đề a
    nb_da_1_d = '\\True $\\left(\\dfrac{%s}{%s}\\right)^6 = \\left(\\dfrac{%s}{%s}\\right)^5 \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (p, q, p, q, p, q, tu_6, mau_6)
    nb_da_1_s = '$\\left(\\dfrac{%s}{%s}\\right)^6 = \\left(\\dfrac{%s}{%s}\\right)^5 + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (p, q, p, q, p, q, tu_6, mau_6)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Ta có $\\left(\\dfrac{%s}{%s}\\right)^6 = \\left(\\dfrac{%s}{%s}\\right)^5 \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s} \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.'''
                    % (p, q, p, q, p, q, tu_5, mau_5, p, q, tu_6, mau_6))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True $\\left(\\dfrac{%s}{%s}\\right)^4 = \\left(\\dfrac{%s}{%s}\\right)^5 : \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (p, q, p, q, p, q, tu_4, mau_4)
    th_da_1_s = '$\\left(\\dfrac{%s}{%s}\\right)^4 = \\dfrac{%s}{%s}$' % (p, q, mau_4, tu_4)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Ta có $\\left(\\dfrac{%s}{%s}\\right)^4 = \\left(\\dfrac{%s}{%s}\\right)^5 : \\dfrac{%s}{%s} = \\dfrac{%s}{%s} \\cdot \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.'''
                    % (p, q, p, q, p, q, tu_5, mau_5, q, p, tu_4, mau_4))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True $\\left(-\\dfrac{%s}{%s}\\right)^5 = -\\dfrac{%s}{%s}$' % (p, q, tu_5, mau_5)
    vd_da_1_s = '$\\left(-\\dfrac{%s}{%s}\\right)^5 = \\dfrac{%s}{%s}$' % (p, q, tu_5, mau_5)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Vì số mũ $5$ là số lẻ nên $\\left(-\\dfrac{%s}{%s}\\right)^5 = -\\left(\\dfrac{%s}{%s}\\right)^5 = -\\dfrac{%s}{%s}$.'''
                    % (p, q, p, q, tu_5, mau_5))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True $\\left(\\dfrac{%s}{%s}\\right)^5 = \\dfrac{%s}{%s}$' % (q, p, mau_5, tu_5)
    vdc_da_1_s = '$\\left(\\dfrac{%s}{%s}\\right)^5 = -\\dfrac{%s}{%s}$' % (q, p, mau_5, tu_5)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Vì $\\dfrac{%s}{%s}$ là nghịch đảo của $\\dfrac{%s}{%s}$ nên $\\left(\\dfrac{%s}{%s}\\right)^5 = \\dfrac{%s^5}{%s^5} = \\dfrac{%s}{%s}$.'''
                     % (q, p, p, q, q, p, q, p, mau_5, tu_5))
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
