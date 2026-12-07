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

def bt_dang18_p2_b3_c4_hh7(self):
    # Dạng 18: Ứng dụng thực tế trong kết cấu giàn kèo mái nhà bằng thép
    ab = random.choice([4, 6, 8])
    bm = ab // 2
    bc = random.choice([6, 8, 10])
    bd = bc // 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A) at (0,2.4);'
        '\\coordinate (B) at (-2.6,0);'
        '\\coordinate (C) at (2.6,0);'
        '\\coordinate (D) at (0,0);'
        '\\coordinate (M) at (-1.3,1.2);'
        '\\coordinate (N) at (1.3,1.2);'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (D)--(M) (D)--(N);'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below left] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (D) circle (1pt) node[below] {$D$};'
        '\\fill (M) circle (1pt) node[above left] {$M$};'
        '\\fill (N) circle (1pt) node[above right] {$N$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một khung kèo mái nhà bằng thép có dạng tam giác $ABC$ với hai mái $AB = AC = %s\\text{ m}$ và thanh xà ngang $BC = %s\\text{ m}$. Người thợ hàn thanh chống đứng $AD$ từ đỉnh nóc $A$ xuống trung điểm $D$ của $BC$, đồng thời hàn hai thanh giằng phụ $DM, DN$ lần lượt nối $D$ với trung điểm $M$ của $AB$ và trung điểm $N$ của $AC$.%s'
        % (ab, bc, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Hai phần khung mái $\\triangle ABD$ và $\\triangle ACD$ bằng nhau nên góc nghiêng hai bên mái $\\widehat{B} = \\widehat{C}$'
    nb_da_1_s = 'Hai phần khung mái $\\triangle ABD$ và $\\triangle ACD$ không bằng nhau nên $\\widehat{B} \\neq \\widehat{C}$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Xét $\\triangle ABD$ và $\\triangle ACD$ có $AB = AC = %s\\text{ m}$, $BD = CD = %s\\text{ m}$ ($D$ là trung điểm $BC$), $AD$ là cạnh chung.\\\\ '
        'Vậy $\\triangle ABD = \\triangle ACD$ (c.c.c), suy ra $\\widehat{B} = \\widehat{C}$ (hai góc tương ứng).'
        % (ab, bd)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Thanh chống đứng $AD$ vuông góc với thanh xà ngang $BC$ tại $D$'
    th_da_1_s = 'Thanh chống đứng $AD$ tạo với thanh xà ngang $BC$ một góc $60^\\circ$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Từ $\\triangle ABD = \\triangle ACD$ suy ra $\\widehat{ADB} = \\widehat{ADC}$. Mà $\\widehat{ADB} + \\widehat{ADC} = 180^\\circ$ (kề bù) nên $\\widehat{ADB} = \\widehat{ADC} = 90^\\circ$, tức $AD \\perp BC$.'
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Hai thanh giằng phụ $DM$ và $DN$ có chiều dài bằng nhau vì $\\triangle BDM = \\triangle CDN$ theo trường hợp cạnh - góc - cạnh'
    vd_da_1_s = 'Hai thanh giằng phụ $DM$ và $DN$ có chiều dài bằng nhau vì $\\triangle BDM = \\triangle CDN$ theo trường hợp góc - cạnh - góc'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Vì $M, N$ lần lượt là trung điểm của $AB, AC$ và $AB = AC = %s\\text{ m}$ nên $BM = CN = %s\\text{ m}$.\\\\ '
        'Xét $\\triangle BDM$ và $\\triangle CDN$ có $BD = CD = %s\\text{ m}$, $\\widehat{B} = \\widehat{C}$, $BM = CN = %s\\text{ m}$. Vậy $\\triangle BDM = \\triangle CDN$ (c.g.c), suy ra $DM = DN$.'
        % (ab, bm, bd, bm)
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Hai góc $\\widehat{ADM}$ và $\\widehat{ADN}$ luôn bằng nhau với mọi thiết kế mái nhà cân đối'
    vdc_da_1_s = 'Góc $\\widehat{ADM}$ luôn bằng $45^\\circ$ với mọi thiết kế mái nhà cân đối'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Vì $\\widehat{ADB} = \\widehat{ADC} = 90^\\circ$ và $\\widehat{BDM} = \\widehat{CDN}$ (do $\\triangle BDM = \\triangle CDN$) nên $\\widehat{ADM} = 90^\\circ - \\widehat{BDM} = 90^\\circ - \\widehat{CDN} = \\widehat{ADN}$.'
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
