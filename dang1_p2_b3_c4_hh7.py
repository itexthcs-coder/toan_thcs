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

def bt_dang1_p2_b3_c4_hh7(self):
    # Dạng 1: Phân biệt vị trí góc xen giữa và góc kề trong hai tam giác bằng nhau
    ab = random.choice([4, 5, 6, 7, 8])
    bc = random.choice([6, 7, 8, 9, 10])
    while bc == ab:
        bc = random.choice([6, 7, 8, 9, 10])
    goc_b = random.choice([50, 55, 60, 65])
    goc_a_sai = random.choice([70, 75, 80, 85])
    goc_b_c = random.choice([45, 50, 55])
    goc_c = random.choice([65, 70, 75])
    goc_m = 180 - goc_b_c - goc_c
    goc_a_4 = random.choice([65, 70, 75, 80])
    goc_n_4 = random.choice([40, 45, 50])
    goc_p_4 = 180 - goc_a_4 - goc_n_4
    goc_p_4_sai = goc_p_4 + 10

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (B) at (0,0);'
        '\\coordinate (C) at (3.2,0);'
        '\\coordinate (A) at (1.1,2.2);'
        '\\coordinate (N) at (4.8,0);'
        '\\coordinate (P) at (8.0,0);'
        '\\coordinate (M) at (5.9,2.2);'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N)--(P)--cycle;'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below left] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (M) circle (1pt) node[above] {$M$};'
        '\\fill (N) circle (1pt) node[below left] {$N$};'
        '\\fill (P) circle (1pt) node[below right] {$P$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    bang_tom_tat = (
        '\\begin{center}'
        '\\begin{tabular}{|c|c|c|}'
        '\\hline '
        'Yếu tố & $\\triangle ABC$ & $\\triangle MNP$ \\\\ '
        '\\hline '
        'Cạnh $1$ & $AB = %s\\text{ cm}$ & $MN = %s\\text{ cm}$ \\\\ '
        '\\hline '
        'Cạnh $2$ & $BC = %s\\text{ cm}$ & $NP = %s\\text{ cm}$ \\\\ '
        '\\hline '
        '\\end{tabular}'
        '\\end{center}'
    ) % (ab, ab, bc, bc)

    noidungcauhoi = (
        'Cho hai tam giác $ABC$ và $MNP$ có $AB = MN = %s\\text{ cm}$, $BC = NP = %s\\text{ cm}$.%s%s'
        % (ab, bc, bang_tom_tat, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Nếu $\\widehat{B} = \\widehat{N} = %s^\\circ$ thì $\\triangle ABC = \\triangle MNP$ theo trường hợp cạnh - góc - cạnh' % goc_b
    nb_da_1_s = 'Nếu $\\widehat{B} = \\widehat{N} = %s^\\circ$ thì $\\triangle ABC = \\triangle MNP$ theo trường hợp góc - cạnh - góc' % goc_b
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Xét hai tam giác $ABC$ và $MNP$ có $AB = MN = %s\\text{ cm}$, $\\widehat{B} = \\widehat{N} = %s^\\circ$ (góc xen giữa hai cạnh), $BC = NP = %s\\text{ cm}$.\\\\ '
        'Do đó $\\triangle ABC = \\triangle MNP$ theo trường hợp cạnh - góc - cạnh (c.g.c), không phải góc - cạnh - góc.'
        % (ab, goc_b, bc)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Nếu $\\widehat{A} = \\widehat{M} = %s^\\circ$ thì chưa đủ điều kiện kết luận $\\triangle ABC = \\triangle MNP$ theo trường hợp cạnh - góc - cạnh' % goc_a_sai
    th_da_1_s = 'Nếu $\\widehat{A} = \\widehat{M} = %s^\\circ$ thì $\\triangle ABC = \\triangle MNP$ theo trường hợp cạnh - góc - cạnh' % goc_a_sai
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Trong $\\triangle ABC$, góc xen giữa hai cạnh $AB$ và $BC$ là $\\widehat{B}$, còn $\\widehat{A}$ là góc đối diện cạnh $BC$.\\\\ '
        'Vì $\\widehat{A}$ và $\\widehat{M}$ không phải là góc xen giữa hai cặp cạnh bằng nhau nên chưa thể kết luận $\\triangle ABC = \\triangle MNP$ theo trường hợp cạnh - góc - cạnh.'
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Nếu $\\widehat{B} = %s^\\circ$, $\\widehat{C} = %s^\\circ$ và $\\widehat{N} = %s^\\circ$, $\\widehat{M} = %s^\\circ$ thì $\\triangle ABC = \\triangle MNP$ theo trường hợp góc - cạnh - góc' % (goc_b_c, goc_c, goc_b_c, goc_m)
    vd_da_1_s = 'Nếu $\\widehat{B} = %s^\\circ$, $\\widehat{C} = %s^\\circ$ và $\\widehat{N} = %s^\\circ$, $\\widehat{M} = %s^\\circ$ thì hai tam giác $ABC$ và $MNP$ không bằng nhau' % (goc_b_c, goc_c, goc_b_c, goc_m)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Xét $\\triangle MNP$ có $\\widehat{P} = 180^\\circ - \\widehat{M} - \\widehat{N} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.\\\\ '
        'Xét $\\triangle ABC$ và $\\triangle MNP$ có $\\widehat{B} = \\widehat{N} = %s^\\circ$, $BC = NP = %s\\text{ cm}$, $\\widehat{C} = \\widehat{P} = %s^\\circ$.\\\\ '
        'Vậy $\\triangle ABC = \\triangle MNP$ (g.c.g).'
        % (goc_m, goc_b_c, goc_c, goc_b_c, bc, goc_c)
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Khi $\\triangle ABC = \\triangle MNP$ và $\\widehat{A} = %s^\\circ$, $\\widehat{N} = %s^\\circ$ thì số đo góc $P$ là $%s^\\circ$' % (goc_a_4, goc_n_4, goc_p_4)
    vdc_da_1_s = 'Khi $\\triangle ABC = \\triangle MNP$ và $\\widehat{A} = %s^\\circ$, $\\widehat{N} = %s^\\circ$ thì số đo góc $P$ là $%s^\\circ$' % (goc_a_4, goc_n_4, goc_p_4_sai)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Vì $\\triangle ABC = \\triangle MNP$ nên $\\widehat{M} = \\widehat{A} = %s^\\circ$ (hai góc tương ứng).\\\\ '
        'Áp dụng định lí tổng ba góc trong $\\triangle MNP$, ta có $\\widehat{P} = 180^\\circ - \\widehat{M} - \\widehat{N} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.'
        % (goc_a_4, goc_a_4, goc_n_4, goc_p_4)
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
