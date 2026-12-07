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

def bt_dang13_p2_b3_c4_hh7(self):
    # Dạng 13: Bài toán dựng điểm đối xứng qua trung điểm đoạn thẳng
    oa = random.choice([5, 6, 7, 8])
    goc_xoy = random.choice([50, 60, 70, 80])
    goc_aom = goc_xoy // 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (x) at (4.5,1.8);'
        '\\coordinate (y) at (4.5,-1.8);'
        '\\coordinate (A) at (2.8,1.12);'
        '\\coordinate (B) at (2.8,-1.12);'
        '\\coordinate (M) at (2.8,0);'
        '\\coordinate (C) at (5.6,0);'
        '\\draw[line width=1pt] (O)--(x) node[above right] {$x$};'
        '\\draw[line width=1pt] (O)--(y) node[below right] {$y$};'
        '\\draw[line width=1pt] (A)--(B) (O)--(C) (A)--(C);'
        '\\fill (O) circle (1pt) node[left] {$O$};'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below] {$B$};'
        '\\fill (M) circle (1pt) node[above right] {$M$};'
        '\\fill (C) circle (1pt) node[right] {$C$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho góc $xOy = %s^\\circ$. Trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho $OA = OB = %s\\text{ cm}$. Gọi $M$ là trung điểm của đoạn thẳng $AB$. Trên tia đối của tia $MO$ lấy điểm $C$ sao cho $MC = MO$.%s'
        % (goc_xoy, oa, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True $\\triangle OAM = \\triangle OBM$ theo trường hợp cạnh - cạnh - cạnh'
    nb_da_1_s = '$\\triangle OAM = \\triangle OBM$ theo trường hợp góc - cạnh - góc'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Xét $\\triangle OAM$ và $\\triangle OBM$ có $OA = OB = %s\\text{ cm}$, $MA = MB$ (vì $M$ là trung điểm của $AB$), $OM$ là cạnh chung.\\\\ '
        'Vậy $\\triangle OAM = \\triangle OBM$ (c.c.c).'
        % oa
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Tia $OM$ là tia phân giác của góc $xOy$ và $\\widehat{AOM} = %s^\\circ$' % goc_aom
    th_da_1_s = 'Tia $OM$ là tia phân giác của góc $xOy$ và $\\widehat{AOM} = %s^\\circ$' % goc_xoy
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Từ $\\triangle OAM = \\triangle OBM$ suy ra $\\widehat{AOM} = \\widehat{BOM}$ (hai góc tương ứng).\\\\ '
        'Mà tia $OM$ nằm giữa hai tia $Ox, Oy$ nên $OM$ là tia phân giác của $\\widehat{xOy}$ và $\\widehat{AOM} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.'
        % (goc_xoy, goc_aom)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True $\\triangle AMC = \\triangle BMO$ theo trường hợp cạnh - góc - cạnh'
    vd_da_1_s = '$\\triangle AMC = \\triangle BMO$ theo trường hợp góc - cạnh - góc'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Xét $\\triangle AMC$ và $\\triangle BMO$ có $MA = MB$, $\\widehat{AMC} = \\widehat{BMO}$ (hai góc đối đỉnh), $MC = MO$ (theo giả thiết).\\\\ '
        'Vậy $\\triangle AMC = \\triangle BMO$ (c.g.c).'
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}$ và $AC // OB$' % oa
    vdc_da_1_s = 'Độ dài đoạn thẳng $AC$ bằng $%s\\text{ cm}$ và $AC \\perp OB$' % oa
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Từ $\\triangle AMC = \\triangle BMO$ (c.g.c) suy ra $AC = BO = %s\\text{ cm}$ (hai cạnh tương ứng) và $\\widehat{MAC} = \\widehat{MBO}$ (hai góc tương ứng).\\\\ '
        'Vì $\\widehat{MAC}$ và $\\widehat{MBO}$ ở vị trí so le trong nên $AC // OB$.'
        % oa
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
