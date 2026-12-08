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

def bt_dang1_p2_b5_c4_hh7(self):
    # Dạng 1: Tính chất tam giác cân và góc ngoài tại đỉnh đáy
    def fmt(val):
        d = Decimal(str(val)).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    goc_A = random.choice([30, 36, 40, 44, 50, 56, 64, 70, 80, 100])
    goc_B = (180 - goc_A) // 2
    goc_ACD = 180 - goc_B
    goc_CAD = Decimal(180 - goc_ACD) / Decimal(2)
    goc_CAD_str = fmt(goc_CAD)
    goc_ACD_sai = goc_ACD - 10 if goc_ACD != 120 else 130
    goc_B_sai = goc_B + 5

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (3,0);\n"
        "\\coordinate (A) at (1.5,3.2);\n"
        "\\coordinate (D) at (6.5,0);\n"
        "\\draw[line width=1pt] (A)--(B)--(D)--(A)--(C);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below] {$B$};\n"
        "\\fill (C) circle (1pt) node[below] {$C$};\n"
        "\\fill (D) circle (1pt) node[below] {$D$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho tam giác $ABC$ cân tại $A$ có góc ở đỉnh $\\widehat{A} = %s^\\circ$. Trên tia đối của tia $CB$ lấy điểm $D$ sao cho $CD = CA$.\\\\\n%s"
        % (goc_A, tikz)
    )

    nb_da_1_d = "\\True Số đo mỗi góc ở đáy của tam giác $ABC$ bằng $%s^\\circ$" % goc_B
    nb_da_1_s = "Số đo mỗi góc ở đáy của tam giác $ABC$ bằng $%s^\\circ$" % goc_B_sai
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        "Vì tam giác $ABC$ cân tại $A$ nên hai góc ở đáy bằng nhau: $\\widehat{ABC} = \\widehat{ACB}$.\\\\ "
        "Ta có $\\widehat{ABC} = \\widehat{ACB} = \\dfrac{180^\\circ - \\widehat{A}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$."
        % (goc_A, goc_B)
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = "\\True Tam giác $ACD$ là tam giác cân tại $C$"
    th_da_1_s = "Tam giác $ACD$ là tam giác cân tại $A$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        "Xét tam giác $ACD$ có $CD = CA$ (theo giả thiết) nên tam giác $ACD$ cân tại đỉnh $C$."
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = "\\True Số đo góc $\\widehat{ACD}$ bằng $%s^\\circ$" % goc_ACD
    vd_da_1_s = "Số đo góc $\\widehat{ACD}$ bằng $%s^\\circ$" % goc_ACD_sai
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        "Vì hai góc $\\widehat{ACB}$ và $\\widehat{ACD}$ là hai góc kề bù nên $\\widehat{ACB} + \\widehat{ACD} = 180^\\circ$.\\\\ "
        "Suy ra $\\widehat{ACD} = 180^\\circ - %s^\\circ = %s^\\circ$."
        % (goc_B, goc_ACD)
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = "\\True Số đo góc $\\widehat{CAD}$ bằng $%s^\\circ$" % goc_CAD_str
    vdc_da_1_s = "Số đo góc $\\widehat{CAD}$ bằng $%s^\\circ$" % fmt(goc_CAD + Decimal(5))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        "Vì tam giác $ACD$ cân tại $C$ nên hai góc ở đáy bằng nhau: $\\widehat{CAD} = \\widehat{CDA}$.\\\\ "
        "Ta có $\\widehat{CAD} = \\dfrac{180^\\circ - \\widehat{ACD}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$."
        % (goc_ACD, goc_CAD_str)
    )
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

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
