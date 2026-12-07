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

def bt_dang5_p2_b3_c4_hh7(self):
    # Dạng 5: Đường thẳng vuông góc tại trung điểm của đoạn thẳng
    ab = random.choice([6, 8, 10, 12])
    ma = ab // 2
    ca = random.choice([5, 6, 7, 8])
    while ca <= ma:
        ca = random.choice([6, 7, 8, 9, 10])
    goc_acm = random.choice([25, 30, 35, 40])
    goc_acb = 2 * goc_acm
    goc_acb_sai = 90 - goc_acm

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A) at (-2.2,0);'
        '\\coordinate (B) at (2.2,0);'
        '\\coordinate (M) at (0,0);'
        '\\coordinate (C) at (0,2.2);'
        '\\coordinate (D) at (0,-2.2);'
        '\\draw[line width=1pt] (A)--(B) (0,2.7)--(0,-2.7) (C)--(A)--(D)--(B)--cycle;'
        '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);'
        '\\fill (A) circle (1pt) node[left] {$A$};'
        '\\fill (B) circle (1pt) node[right] {$B$};'
        '\\fill (M) circle (1pt) node[below left] {$M$};'
        '\\fill (C) circle (1pt) node[above right] {$C$};'
        '\\fill (D) circle (1pt) node[below right] {$D$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho đoạn thẳng $AB = %s\\text{ cm}$ có trung điểm là $M$. Vẽ đường thẳng $d$ vuông góc với $AB$ tại $M$. Lấy điểm $C$ thuộc đường thẳng $d$ ($C \\neq M$) sao cho $CA = %s\\text{ cm}$. Trên tia đối của tia $MC$ lấy điểm $D$ sao cho $MD = MC$.%s'
        % (ab, ca, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True $\\triangle CMA = \\triangle CMB$ theo trường hợp cạnh - góc - cạnh'
    nb_da_1_s = '$\\triangle CMA = \\triangle CMB$ theo trường hợp góc - cạnh - góc'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Vì $M$ là trung điểm của $AB$ nên $MA = MB = \\dfrac{%s}{2} = %s\\text{ cm}$. Vì $d \\perp AB$ tại $M$ nên $\\widehat{CMA} = \\widehat{CMB} = 90^\\circ$.\\\\ '
        'Xét $\\triangle CMA$ và $\\triangle CMB$ có $MA = MB$, $\\widehat{CMA} = \\widehat{CMB} = 90^\\circ$, $MC$ là cạnh chung. Vậy $\\triangle CMA = \\triangle CMB$ (c.g.c).'
        % (ab, ma)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Độ dài đoạn thẳng $CB$ bằng $%s\\text{ cm}$' % ca
    th_da_1_s = 'Độ dài đoạn thẳng $CB$ bằng $%s\\text{ cm}$' % ma
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Vì $\\triangle CMA = \\triangle CMB$ (c.g.c) nên $CB = CA = %s\\text{ cm}$ (hai cạnh tương ứng).' % ca
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Nếu $\\widehat{ACM} = %s^\\circ$ thì số đo góc $ACB$ bằng $%s^\\circ$' % (goc_acm, goc_acb)
    vd_da_1_s = 'Nếu $\\widehat{ACM} = %s^\\circ$ thì số đo góc $ACB$ bằng $%s^\\circ$' % (goc_acm, goc_acb_sai)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Từ $\\triangle CMA = \\triangle CMB$ suy ra $\\widehat{BCM} = \\widehat{ACM} = %s^\\circ$ (hai góc tương ứng).\\\\ '
        'Vì tia $CM$ nằm giữa hai tia $CA$ và $CB$ nên $\\widehat{ACB} = \\widehat{ACM} + \\widehat{BCM} = %s^\\circ + %s^\\circ = %s^\\circ$.'
        % (goc_acm, goc_acm, goc_acm, goc_acb)
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True $\\triangle CAD = \\triangle CBD$ theo trường hợp cạnh - góc - cạnh'
    vdc_da_1_s = '$\\triangle CAD = \\triangle CBD$ theo trường hợp góc - cạnh - góc'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Xét $\\triangle CAD$ và $\\triangle CBD$ có $CA = CB$, $\\widehat{ACD} = \\widehat{BCD}$ (vì $\\widehat{ACM} = \\widehat{BCM}$), $CD$ là cạnh chung.\\\\ '
        'Vậy $\\triangle CAD = \\triangle CBD$ (c.g.c).'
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
