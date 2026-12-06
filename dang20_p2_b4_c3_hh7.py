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

def bt_dang20_p2_b4_c3_hh7(self):
    # Dạng 20 (Thực tế 5): Lắp đặt kệ gỗ treo tường và thanh giằng chéo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_giang = random.choice([35, 40, 45, 50, 55])
        goc_tu = 180 - goc_giang
        goc_phu = 90 - goc_giang
        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0)--(0,3.2) node[above] {Thanh trái $a$};\n'
            '\\draw[line width=1pt] (3.2,0)--(3.2,3.2) node[above] {Thanh phải $b$};\n'
            '\\draw[line width=1pt] (-0.5,2.5)--(3.7,2.5) node[right] {Tấm ván $c$};\n'
            '\\coordinate (A) at (0,0.6);\n'
            '\\coordinate (B) at (3.2,2.0);\n'
            '\\coordinate (C) at (1.8,0.2);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt, dashed] (B)--(C);\n'
            '\\draw[line width=1pt] (0,2.25)--(0.25,2.25)--(0.25,2.5);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[right] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Bác thợ mộc lắp hai thanh giá đỡ $a$ và $b$ song song theo phương thẳng đứng trên tường để đặt một tấm ván nằm ngang $c$. '
            'Bác đo góc tạo bởi tấm ván $c$ với thanh giá đỡ bên trái $a$ thấy bằng $90^\\circ$. '
            'Đồng thời, bác gắn thêm một thanh giằng chéo $AB$ nối từ thanh bên trái sang thanh bên phải tạo với thanh bên trái một góc nhọn bằng $%s^\\circ$ (như hình vẽ).\\\\\n'
            '%s' % (goc_giang, hinh_ve)
        )

        # Ý a
        nb_da_1_d = '\\True Tấm ván nằm ngang $c$ cũng vuông góc với thanh giá đỡ bên phải $b$'
        nb_da_1_s = 'Tấm ván nằm ngang $c$ tạo với thanh giá đỡ bên phải $b$ một góc nhọn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            'Vì $a // b$ và $c \\perp a$ nên theo định lí quan hệ vuông góc và song song, tấm ván $c$ cũng vuông góc với thanh giá đỡ bên phải $b$.'
        )
        list_nb_2 = [loigiai_nb_1]

        # Ý b
        th_da_1_d = '\\True Thanh giằng chéo $AB$ tạo với thanh giá đỡ bên phải $b$ một góc tù (ở vị trí trong cùng phía với góc $%s^\\circ$) có số đo bằng $%s^\\circ$' % (goc_giang, goc_tu)
        th_da_1_s = 'Thanh giằng chéo $AB$ tạo với thanh giá đỡ bên phải $b$ một góc tù có số đo bằng $%s^\\circ$' % (goc_tu - 10)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            'Vì $a // b$ nên hai góc trong cùng phía tạo bởi thanh giằng $AB$ với hai thanh giá đỡ $a, b$ bù nhau. Do đó góc tù tại $B$ bằng $180^\\circ - %s^\\circ = %s^\\circ$.' % (goc_giang, goc_tu)
        )
        list_th_2 = [loigiai_th_1]

        # Ý c
        vd_da_1_d = '\\True Nếu lắp thanh giằng chéo thứ hai đi qua $B$ và vuông góc với $AB$, thì thanh giằng thứ hai này tạo với thanh giá đỡ $b$ một góc nhọn bằng $%s^\\circ$' % (goc_phu)
        vd_da_1_s = 'Nếu lắp thanh giằng chéo thứ hai đi qua $B$ và vuông góc với $AB$, thì thanh giằng thứ hai này tạo với thanh giá đỡ $b$ một góc nhọn bằng $%s^\\circ$' % (goc_giang)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            'Góc nhọn tạo bởi $AB$ và thanh $b$ bằng $%s^\\circ$ (so le trong với góc $%s^\\circ$ tại $A$). '
            'Vì thanh giằng thứ hai đi qua $B$ và vuông góc với $AB$ nên nó tạo với thanh $b$ một góc nhọn phụ với $%s^\\circ$, bằng $90^\\circ - %s^\\circ = %s^\\circ$.' % (goc_giang, goc_giang, goc_giang, goc_giang, goc_phu)
        )
        list_vd_2 = [loigiai_vd_1]

        # Ý d
        vdc_da_1_d = '\\True Nếu đo được góc tạo bởi tấm ván ngang với thanh bên trái là $90^\\circ$ và với thanh bên phải là $92^\\circ$ thì hai thanh giá đỡ không song song với nhau'
        vdc_da_1_s = 'Nếu đo được góc tạo bởi tấm ván ngang với thanh bên trái là $90^\\circ$ và với thanh bên phải là $92^\\circ$ thì hai thanh giá đỡ vẫn song song với nhau'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            'Hai góc ở vị trí đồng vị (hoặc trong cùng phía) có tổng là $90^\\circ + 92^\\circ = 182^\\circ \\neq 180^\\circ$ (và hai góc đồng vị $90^\\circ \\neq 88^\\circ$), do đó hai thanh giá đỡ không song song với nhau.'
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
