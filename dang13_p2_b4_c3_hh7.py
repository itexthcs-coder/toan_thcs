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

def bt_dang13_p2_b4_c3_hh7(self):
    # Dạng 13: Hệ thống nhiều đường thẳng song song và vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_duong_ngang = random.choice([3, 4])
        so_cap_ss_ngang = so_duong_ngang * (so_duong_ngang - 1) // 2
        tong_cap_ss = so_cap_ss_ngang + 1
        tong_cap_vg = so_duong_ngang * 2
        if so_duong_ngang == 3:
            ds_ten = '$d_1, d_2, d_3$'
            giai_thich_ss = 'gồm $(d_1, d_2)$, $(d_2, d_3)$, $(d_1, d_3)$ và $(d_4, d_5)$'
            hinh_ve = (
                '\\begin{center}\n'
                '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\draw[line width=1pt] (-1.5,2.0)--(3.0,2.0) node[right] {$d_1$};\n'
                '\\draw[line width=1pt] (-1.5,1.0)--(3.0,1.0) node[right] {$d_2$};\n'
                '\\draw[line width=1pt] (-1.5,0.0)--(3.0,0.0) node[right] {$d_3$};\n'
                '\\draw[line width=1pt] (0.0,-0.6)--(0.0,2.6) node[above] {$d_4$};\n'
                '\\draw[line width=1pt] (1.6,-0.6)--(1.6,2.6) node[above] {$d_5$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}'
            )
            de_bai = (
                'Vẽ năm đường thẳng phân biệt $d_1, d_2, d_3, d_4, d_5$ sao cho $d_1 // d_2$, $d_2 // d_3$, $d_4 \\perp d_1$ và $d_5 // d_4$ (như hình vẽ).\\\\\n'
                '%s' % (hinh_ve)
            )
        else:
            ds_ten = '$d_1, d_2, d_3, d_4$'
            giai_thich_ss = 'gồm $6$ cặp trong nhóm $(d_1, d_2, d_3, d_4)$ và $1$ cặp $(d_5, d_6)$'
            hinh_ve = (
                '\\begin{center}\n'
                '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\draw[line width=1pt] (-1.5,2.4)--(3.0,2.4) node[right] {$d_1$};\n'
                '\\draw[line width=1pt] (-1.5,1.6)--(3.0,1.6) node[right] {$d_2$};\n'
                '\\draw[line width=1pt] (-1.5,0.8)--(3.0,0.8) node[right] {$d_3$};\n'
                '\\draw[line width=1pt] (-1.5,0.0)--(3.0,0.0) node[right] {$d_4$};\n'
                '\\draw[line width=1pt] (0.0,-0.6)--(0.0,3.0) node[above] {$d_5$};\n'
                '\\draw[line width=1pt] (1.6,-0.6)--(1.6,3.0) node[above] {$d_6$};\n'
                '\\end{tikzpicture}\n'
                '\\end{center}'
            )
            de_bai = (
                'Vẽ sáu đường thẳng phân biệt $d_1, d_2, d_3, d_4, d_5, d_6$ sao cho $d_1 // d_2$, $d_2 // d_3$, $d_3 // d_4$, $d_5 \\perp d_1$ và $d_6 // d_5$ (như hình vẽ).\\\\\n'
                '%s' % (hinh_ve)
            )
        noidungcauhoi = de_bai

        # Ý a
        nb_da_1_d = '\\True Trong hình vẽ có tất cả $%s$ cặp đường thẳng song song với nhau' % (tong_cap_ss)
        nb_da_1_s = 'Trong hình vẽ có tất cả $%s$ cặp đường thẳng song song với nhau' % (tong_cap_ss - 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Theo tính chất bắc cầu của quan hệ song song, các đường thẳng nằm ngang %s đôi một song song với nhau tạo thành $%s$ cặp, cùng với $1$ cặp đường thẳng đứng song song nên có tất cả $%s$ cặp đường thẳng song song.' % (ds_ten, so_cap_ss_ngang, tong_cap_ss)
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        duong_doc_1 = '$d_4$' if so_duong_ngang == 3 else '$d_5$'
        duong_doc_2 = '$d_5$' if so_duong_ngang == 3 else '$d_6$'
        th_da_1_d = '\\True Đường thẳng %s vuông góc với tất cả các đường thẳng %s' % (duong_doc_1, ds_ten)
        th_da_1_s = 'Đường thẳng %s chỉ vuông góc với đường thẳng $d_1$' % (duong_doc_1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì một đường thẳng vuông góc với một trong hai đường thẳng song song thì cũng vuông góc với đường thẳng còn lại, nên %s vuông góc với toàn bộ các đường thẳng %s.' % (duong_doc_1, ds_ten)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Đường thẳng %s cũng vuông góc với đường thẳng $d_3$' % (duong_doc_2)
        vd_da_1_s = 'Đường thẳng %s song song với đường thẳng $d_3$' % (duong_doc_2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Vì %s // %s và %s $\\perp d_3$ nên suy ra %s $\\perp d_3$.' % (duong_doc_2, duong_doc_1, duong_doc_1, duong_doc_2)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Trong hình vẽ có tất cả $%s$ cặp đường thẳng vuông góc với nhau' % (tong_cap_vg)
        vdc_da_1_s = 'Trong hình vẽ có tất cả $%s$ cặp đường thẳng vuông góc với nhau' % (tong_cap_vg - 2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Mỗi đường thẳng đứng (%s và %s) đều vuông góc với cả $%s$ đường thẳng nằm ngang (%s), do đó số cặp đường thẳng vuông góc là $2 \\cdot %s = %s$ cặp.' % (duong_doc_1, duong_doc_2, so_duong_ngang, ds_ten, so_duong_ngang, tong_cap_vg)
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
