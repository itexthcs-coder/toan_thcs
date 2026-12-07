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

def bt_dang20_p2_b3_c4_hh7(self):
    # Dạng 20: Ứng dụng thực tế dụng cụ cơ khí chia đôi góc trên tấm kim loại
    oa = random.choice([12, 15, 18, 20])
    ac = random.choice([8, 10, 12])
    goc_xoy = random.choice([60, 70, 80, 90])
    goc_aoc = goc_xoy // 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (x) at (4.8,1.9);'
        '\\coordinate (y) at (4.8,-1.9);'
        '\\coordinate (A) at (2.4,0.95);'
        '\\coordinate (B) at (2.4,-0.95);'
        '\\coordinate (C) at (4.2,0);'
        '\\coordinate (I) at (2.4,0);'
        '\\draw[line width=1pt] (O)--(x) node[above right] {$x$};'
        '\\draw[line width=1pt] (O)--(y) node[below right] {$y$};'
        '\\draw[line width=1pt] (A)--(C)--(B) (O)--(C) (A)--(B);'
        '\\fill (O) circle (1pt) node[left] {$O$};'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below] {$B$};'
        '\\fill (C) circle (1pt) node[right] {$C$};'
        '\\fill (I) circle (1pt) node[above right] {$I$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một dụng cụ cơ khí dùng để chia đôi góc trên tấm kim loại gồm $4$ thanh thép nối khớp động tại các chốt $O, A, B, C$ sao cho $OA = OB = %s\\text{ cm}$ và $AC = BC = %s\\text{ cm}$. Khi đặt chốt $O$ trùng với đỉnh góc $xOy = %s^\\circ$, ép hai thanh $OA, OB$ sát vào hai cạnh $Ox, Oy$ của góc, người thợ vạch theo thanh nối $OC$. Gọi $I$ là giao điểm của đoạn nối hai chốt $AB$ với thanh $OC$.%s'
        % (oa, ac, goc_xoy, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True $\\triangle OAC = \\triangle OBC$ theo trường hợp cạnh - cạnh - cạnh'
    nb_da_1_s = '$\\triangle OAC = \\triangle OBC$ theo trường hợp góc - cạnh - góc'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Xét $\\triangle OAC$ và $\\triangle OBC$ có $OA = OB = %s\\text{ cm}$, $AC = BC = %s\\text{ cm}$, $OC$ là cạnh chung. Vậy $\\triangle OAC = \\triangle OBC$ (c.c.c).'
        % (oa, ac)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Đường vạch theo thanh nối $OC$ chia đôi góc $xOy$ thành hai góc bằng nhau mỗi góc $%s^\\circ$' % goc_aoc
    th_da_1_s = 'Đường vạch theo thanh nối $OC$ chia đôi góc $xOy$ thành hai góc bằng nhau mỗi góc $%s^\\circ$' % goc_xoy
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Từ $\\triangle OAC = \\triangle OBC$ suy ra $\\widehat{AOC} = \\widehat{BOC}$ (hai góc tương ứng).\\\\ '
        'Mà tia $OC$ nằm giữa hai tia $Ox, Oy$ nên $OC$ là tia phân giác của $\\widehat{xOy}$ và $\\widehat{AOC} = \\widehat{BOC} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.'
        % (goc_xoy, goc_aoc)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True $\\triangle OAI = \\triangle OBI$ theo trường hợp cạnh - góc - cạnh'
    vd_da_1_s = '$\\triangle OAI = \\triangle OBI$ theo trường hợp góc - cạnh - góc'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Xét $\\triangle OAI$ và $\\triangle OBI$ có $OA = OB = %s\\text{ cm}$, $\\widehat{AOI} = \\widehat{BOI}$ ($OC$ là tia phân giác), $OI$ là cạnh chung.\\\\ '
        'Vậy $\\triangle OAI = \\triangle OBI$ (c.g.c).'
        % oa
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Thanh nối $OC$ luôn vuông góc với đoạn thẳng nối hai chốt $AB$ tại trung điểm $I$'
    vdc_da_1_s = 'Thanh nối $OC$ chỉ vuông góc với đoạn thẳng $AB$ khi $\\widehat{xOy} = 90^\\circ$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Từ $\\triangle OAI = \\triangle OBI$ (c.g.c) suy ra $IA = IB$ (tức $I$ là trung điểm của $AB$) và $\\widehat{OIA} = \\widehat{OIB}$.\\\\ '
        'Mà $\\widehat{OIA} + \\widehat{OIB} = 180^\\circ$ (kề bù) nên $\\widehat{OIA} = \\widehat{OIB} = 90^\\circ$, do đó $OC \\perp AB$ tại trung điểm $I$ với mọi góc $xOy$.'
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
