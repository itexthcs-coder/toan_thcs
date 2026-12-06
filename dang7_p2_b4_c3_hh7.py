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

def bt_dang7_p2_b4_c3_hh7(self):
    # Dạng 7: Chứng minh định lí về hai góc kề bù có tỉ số k
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4, 5])
        boc = 180 // (k + 1)
        aob = k * boc
        half_aob = Rational(aob, 2)
        doc = half_aob + boc
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (-2.8,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (B) at (1.5,2.0);\n'
            '\\coordinate (D) at (-1.2,2.2);\n'
            '\\draw[line width=1pt] (A)--(C) (O)--(B);\n'
            '\\draw[line width=1pt, dashed] (O)--(D);\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Xét định lí: "Nếu hai góc kề bù có số đo góc này gấp $%s$ lần số đo góc kia thì góc lớn hơn bằng $%s^\\circ$". '
            'Cho $\\widehat{AOB}$ và $\\widehat{BOC}$ là hai góc kề bù với $\\widehat{AOB} = %s\\widehat{BOC}$ (như hình vẽ).\\\\\n'
            '%s' % (k, aob, k, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True Giả thiết của định lí là $\\widehat{AOB}$ và $\\widehat{BOC}$ là hai góc kề bù và $\\widehat{AOB} = %s\\widehat{BOC}$' % (k)
        nb_da_1_s = 'Giả thiết của định lí là $\\widehat{AOB} = %s^\\circ$' % (aob)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Phần điều kiện đã cho trước từ "thì" là $\\widehat{AOB}$ và $\\widehat{BOC}$ là hai góc kề bù và $\\widehat{AOB} = %s\\widehat{BOC}$, đây là giả thiết của định lí.' % (k)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True Thay giả thiết vào hệ thức tổng hai góc kề bù, ta suy ra $%s\\widehat{BOC} = 180^\\circ$' % (k + 1)
        th_da_1_s = 'Thay giả thiết vào hệ thức tổng hai góc kề bù, ta suy ra $%s\\widehat{BOC} = 180^\\circ$' % (k)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì $\\widehat{AOB}$ và $\\widehat{BOC}$ là hai góc kề bù nên $\\widehat{AOB} + \\widehat{BOC} = 180^\\circ$. '
            'Thay $\\widehat{AOB} = %s\\widehat{BOC}$ vào ta được $%s\\widehat{BOC} + \\widehat{BOC} = 180^\\circ \\Rightarrow %s\\widehat{BOC} = 180^\\circ$.' % (k, k, k + 1)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Số đo của góc nhỏ hơn $\\widehat{BOC}$ bằng $%s^\\circ$ và góc lớn hơn $\\widehat{AOB}$ bằng $%s^\\circ$' % (boc, aob)
        vd_da_1_s = 'Số đo của góc nhỏ hơn $\\widehat{BOC}$ bằng $%s^\\circ$' % (boc + 5)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Từ $%s\\widehat{BOC} = 180^\\circ$, ta tính được $\\widehat{BOC} = \\dfrac{180^\\circ}{%s} = %s^\\circ$. '
            'Từ đó suy ra $\\widehat{AOB} = %s \\cdot %s^\\circ = %s^\\circ$.' % (k + 1, k + 1, boc, k, boc, aob)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        str_doc = str(doc).replace('.', ',') if '.' in str(float(doc)) else str(int(doc))
        if doc.q == 2:
            str_doc = '%s,5' % (doc.p // 2)
        else:
            str_doc = str(int(doc))
        vdc_da_1_d = '\\True Nếu vẽ tia phân giác $OD$ của $\\widehat{AOB}$ thì $\\widehat{DOC} = %s^\\circ$' % (str_doc)
        vdc_da_1_s = 'Nếu vẽ tia phân giác $OD$ của $\\widehat{AOB}$ thì $OD \\perp OC$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Vì $OD$ là tia phân giác của $\\widehat{AOB}$ nên $\\widehat{DOB} = \\dfrac{\\widehat{AOB}}{2} = \\dfrac{%s^\\circ}{2}$.\\\\ '
            'Do tia $OB$ nằm giữa hai tia $OD$ và $OC$ nên $\\widehat{DOC} = \\widehat{DOB} + \\widehat{BOC} = %s^\\circ \\neq 90^\\circ$.' % (aob, str_doc)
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
        if 1 <= count_true_answers(answers) <= 3:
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
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
