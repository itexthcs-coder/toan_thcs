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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang16_p2_b2_c9_hh8(self):
    # Dạng 16 (Thực tế): Đo chiều cao cây xanh bằng bóng nắng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        coc_cao = Decimal(str(random.choice(['1.5', '1.6', '1.8', '2.0'])))
        bong_coc = Decimal(str(random.choice(['1.2', '1.5', '2.4'])))
        ti_so = random.choice([5, 6, 7, 8])
        bong_cay = bong_coc * ti_so
        cao_cay = coc_cao * ti_so

        bong_coc_2 = bong_coc + Decimal('0.6')
        bong_cay_2 = bong_coc_2 * ti_so
        bong_cay_2_sai = bong_cay + Decimal('0.6')

        str_coc_cao = str(coc_cao).replace('.', ',')
        str_bong_coc = str(bong_coc).replace('.', ',')
        str_bong_cay = str(bong_cay).replace('.', ',')
        str_cao_cay = str(cao_cay).replace('.', ',')
        str_bong_coc_2 = str(bong_coc_2).replace('.', ',')
        str_bong_cay_2 = str(bong_cay_2).replace('.', ',')
        str_bong_cay_2_sai = str(bong_cay_2_sai).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (A) at (0,1.4);\n'
            '\\coordinate (C) at (1.2,0);\n'
            '\\coordinate (E) at (3.2,0);\n'
            '\\coordinate (D) at (3.2,3.2);\n'
            '\\coordinate (F) at (6.0,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C) (D)--(E)--(F);\n'
            '\\draw[line width=1pt, dashed] (A)--(C) (D)--(F);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above] {$D$};\n'
            '\\fill (E) circle (1pt) node[below] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        bang_du_lieu = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Đối tượng & Chiều cao & Độ dài bóng nắng \\\\ \n'
            '\\hline\n'
            'Chiếc cọc $AB$ & $%s\\text{ m}$ & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            'Cây cổ thụ $DE$ & $?$ & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (str_coc_cao, str_bong_coc, str_bong_cay)

        noidungcauhoi = (
            '''Vào cùng một thời điểm trong ngày, tia nắng mặt trời tạo với mặt đất một góc như nhau. Một chiếc cọc $AB$ thẳng đứng cao $%s\\text{ m}$ có bóng trên mặt đất là $BC = %s\\text{ m}$, cùng lúc đó một cây cổ thụ $DE$ mọc thẳng đứng có bóng trên mặt đất là $EF = %s\\text{ m}$.\\
%s
%s''' % (str_coc_cao, str_bong_coc, str_bong_cay, bang_du_lieu, hinh_ve)
        )

        # Mệnh đề a (Nhận biết)
        nb_da_1_d = '\\True Hai tam giác vuông $ABC$ và $DEF$ đồng dạng với nhau theo trường hợp góc – góc'
        nb_da_1_s = 'Hai tam giác vuông $ABC$ và $DEF$ đồng dạng với nhau theo trường hợp cạnh – cạnh – cạnh'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        nb_da_1 = random.choice(list_nb_da_1)
        list_nb_1 = [nb_da_1]
        loigiai_nb_1 = (
            '''Vì cột và cây đều mọc thẳng đứng nên $\\widehat{ABC} = \\widehat{DEF} = 90^\\circ$. Cùng một thời điểm tia nắng tạo với mặt đất góc như nhau nên $\\widehat{ACB} = \\widehat{DFE}$.\\
Vậy $\\triangle ABC \\backsim \\triangle DEF$ (g.g).'''
        )
        list_nb_2 = [loigiai_nb_1]

        # Mệnh đề b (Thông hiểu)
        th_da_1_d = '\\True Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle DEF$ là $\\dfrac{1}{%s}$' % ti_so
        th_da_1_s = 'Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle DEF$ là $%s$' % ti_so
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        th_da_1 = random.choice(list_th_da_1)
        list_th_1 = [th_da_1]
        loigiai_th_1 = (
            '''Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle DEF$ là $k = \\dfrac{BC}{EF} = \\dfrac{%s}{%s} = \\dfrac{1}{%s}$.'''
            % (str_bong_coc, str_bong_cay, ti_so)
        )
        list_th_2 = [loigiai_th_1]

        # Mệnh đề c (Vận dụng)
        vd_da_1_d = '\\True Chiều cao của cây cổ thụ là $%s\\text{ m}$' % str_cao_cay
        vd_da_1_s = 'Chiều cao của cây cổ thụ là $%s\\text{ m}$' % str(cao_cay + Decimal('1.5')).replace('.', ',')
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        vd_da_1 = random.choice(list_vd_da_1)
        list_vd_1 = [vd_da_1]
        loigiai_vd_1 = (
            '''Vì $\\triangle ABC \\backsim \\triangle DEF$ nên $\\dfrac{AB}{DE} = \\dfrac{BC}{EF} = \\dfrac{1}{%s}$.\\
Suy ra chiều cao của cây là $DE = %s \\cdot %s = %s\\text{ (m)}$.'''
            % (ti_so, str_coc_cao, ti_so, str_cao_cay)
        )
        list_vd_2 = [loigiai_vd_1]

        # Mệnh đề d (Vận dụng cao)
        vdc_da_1_d = '\\True Một giờ sau, nếu bóng của chiếc cọc dài $%s\\text{ m}$ thì bóng của cây cổ thụ lúc đó dài $%s\\text{ m}$' % (str_bong_coc_2, str_bong_cay_2)
        vdc_da_1_s = 'Một giờ sau, nếu bóng của chiếc cọc dài $%s\\text{ m}$ thì bóng của cây cổ thụ lúc đó dài $%s\\text{ m}$' % (str_bong_coc_2, str_bong_cay_2_sai)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        vdc_da_1 = random.choice(list_vdc_da_1)
        list_vdc_1 = [vdc_da_1]
        loigiai_vdc_1 = (
            '''Vì chiều cao cây vẫn gấp $%s$ lần chiều cao cọc nên bóng của cây cũng gấp $%s$ lần bóng của cọc.\\
Do đó bóng của cây lúc sau dài $%s \\cdot %s = %s\\text{ (m)}$.'''
            % (ti_so, ti_so, str_bong_coc_2, ti_so, str_bong_cay_2)
        )
        list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        
        if 1 <= true_count <= 3:
            break

    # Gán lại vào list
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

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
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
