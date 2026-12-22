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

def bt_dang19_p2_b1_c7_ds7(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Người 1
    p1_choices = [
        (Decimal('1.6'), Decimal('25')),
        (Decimal('1.6'), Decimal('20')),
        (Decimal('1.6'), Decimal('22.5')),
        (Decimal('1.5'), Decimal('20')),
        (Decimal('1.5'), Decimal('24')),
        (Decimal('1.7'), Decimal('20')),
    ]
    h1_dec, bmi1_dec = random.choice(p1_choices)
    h1_sq = h1_dec * h1_dec
    m1_dec = bmi1_dec * h1_sq
    str_m1 = fmt_vn(m1_dec)
    str_h1 = fmt_vn(h1_dec)
    str_h1_sq = fmt_vn(h1_sq)
    str_bmi1 = fmt_vn(bmi1_dec)
    wrong_bmi1 = fmt_vn(bmi1_dec + Decimal('5'))

    # Người 2 (Vận động viên)
    p2_choices = [
        (Decimal('1.8'), Decimal('22.5'), 'bình thường', 'thừa cân'),
        (Decimal('1.75'), Decimal('24'), 'bình thường', 'thừa cân'),
        (Decimal('1.6'), Decimal('17.5'), 'gầy (thiếu cân)', 'bình thường'),
        (Decimal('1.7'), Decimal('26'), 'thừa cân', 'bình thường'),
        (Decimal('1.8'), Decimal('20'), 'bình thường', 'gầy (thiếu cân)'),
    ]
    h2_dec, bmi2_dec, cat2_true, cat2_false = random.choice(p2_choices)
    h2_sq = h2_dec * h2_dec
    m2_dec = bmi2_dec * h2_sq
    str_m2 = fmt_vn(m2_dec)
    str_h2 = fmt_vn(h2_dec)
    str_h2_sq = fmt_vn(h2_sq)
    str_bmi2 = fmt_vn(bmi2_dec)

    bang_bmi = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Phân loại thể trạng (WHO)} & \\textbf{Chỉ số $\\text{BMI}$} \\\\ \\hline\n'
        'Gầy (thiếu cân) & $\\text{BMI} < 18,5$ \\\\ \\hline\n'
        'Bình thường & $18,5 \\le \\text{BMI} < 25$ \\\\ \\hline\n'
        'Thừa cân & $\\text{BMI} \\ge 25$ \\\\ \\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Trong y học, chỉ số khối cơ thể $\\text{BMI}$ dùng để đánh giá tình trạng thể trạng của người trưởng thành, được tính bởi biểu thức $\\text{BMI} = \\dfrac{m}{h^2}$, trong đó $m$ là cân nặng ($\\text{kg}$) và $h$ là chiều cao ($\\text{m}$). Cho bảng phân loại sau:%s' % bang_bmi)

    nb_da_1_d = '\\True Biểu thức tính $\\text{BMI}$ là một biểu thức đại số gồm hai biến là $m$ và $h$'
    nb_da_1_s = 'Biểu thức tính $\\text{BMI}$ là một biểu thức số'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Một người nặng $%s\\text{ kg}$ và cao $%s\\text{ m}$ thì có chỉ số $\\text{BMI}$ bằng $%s$' % (str_m1, str_h1, str_bmi1)
    th_da_1_s = 'Một người nặng $%s\\text{ kg}$ và cao $%s\\text{ m}$ thì có chỉ số $\\text{BMI}$ bằng $%s$' % (str_m1, str_h1, wrong_bmi1)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Nếu hai người có cùng chiều cao $h$, người nào có cân nặng $m$ lớn hơn thì chỉ số $\\text{BMI}$ lớn hơn'
    vd_da_1_s = 'Nếu hai người có cùng chiều cao $h$, người nào có cân nặng $m$ lớn hơn thì chỉ số $\\text{BMI}$ nhỏ hơn'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Một vận động viên cao $%s\\text{ m}$ và nặng $%s\\text{ kg}$ có chỉ số $\\text{BMI}$ bằng $%s$ (thuộc mức %s)' % (str_h2, str_m2, str_bmi2, cat2_true)
    vdc_da_1_s = 'Một vận động viên cao $%s\\text{ m}$ và nặng $%s\\text{ kg}$ thuộc mức %s' % (str_h2, str_m2, cat2_false)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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

    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + ('Biểu thức $\\dfrac{m}{h^2}$ chứa hai chữ $m$ và $h$ đại diện cho cân nặng và chiều cao nên là biểu thức đại số gồm hai biến $m$ và $h$.')
    loigiai_th_1 = ('Đúng. ' if '\\True' in th_da_1 else 'Sai. ') + ('Thay $m = %s$ và $h = %s$ vào biểu thức, ta được: $\\text{BMI} = \\dfrac{%s}{%s^2} = \\dfrac{%s}{%s} = %s$.' % (str_m1, str_h1, str_m1, str_h1, str_m1, str_h1_sq, str_bmi1))
    loigiai_vd_1 = ('Đúng. ' if '\\True' in vd_da_1 else 'Sai. ') + ('Khi cùng mẫu số dương $h^2$, phân số $\\dfrac{m}{h^2}$ có tử số $m$ càng lớn thì giá trị của biểu thức càng lớn.')
    loigiai_vdc_1 = ('Đúng. ' if '\\True' in vdc_da_1 else 'Sai. ') + ('Thay $m = %s$ và $h = %s$ vào biểu thức, ta được: $\\text{BMI} = \\dfrac{%s}{%s^2} = \\dfrac{%s}{%s} = %s$, thuộc mức %s.' % (str_m2, str_h2, str_m2, str_h2, str_m2, str_h2_sq, str_bmi2, cat2_true))

    list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
    list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
    list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
    list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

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
