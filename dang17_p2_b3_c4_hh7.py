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

def bt_dang17_p2_b3_c4_hh7(self):
    # Dạng 17: Ứng dụng thực tế đo khoảng cách từ bờ biển ra ngọn hải đăng ngoài đảo
    ac = random.choice([80, 100, 120, 150])
    goc_acb = random.choice([70, 75, 80])
    goc_ced = 90 - goc_acb
    de = random.choice([280, 320, 360, 400])

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (A) at (-2.2,0);'
        '\\coordinate (C) at (0,0);'
        '\\coordinate (D) at (2.2,0);'
        '\\coordinate (B) at (-2.2,2.2);'
        '\\coordinate (E) at (2.2,-2.2);'
        '\\draw[line width=1pt] (A)--(D) (D)--(E) (B)--(E);'
        '\\draw[line width=1pt, dashed] (A)--(B);'
        '\\draw[line width=1pt] (-2.2,0.25)--(-1.95,0.25)--(-1.95,0);'
        '\\draw[line width=1pt] (2.2,-0.25)--(1.95,-0.25)--(1.95,0);'
        '\\fill (A) circle (1pt) node[below left] {$A$};'
        '\\fill (C) circle (1pt) node[above right] {$C$};'
        '\\fill (D) circle (1pt) node[above right] {$D$};'
        '\\fill (B) circle (1pt) node[above left] {$B$};'
        '\\fill (E) circle (1pt) node[below right] {$E$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Để đo khoảng cách từ điểm $A$ trên bờ biển thẳng đến ngọn hải đăng tại vị trí $B$ ngoài đảo, người ta chọn điểm $C$ trên bờ biển sao cho $AC \\perp AB$ và $AC = %s\\text{ m}$, đo được $\\widehat{ACB} = %s^\\circ$. Trên bờ biển lấy điểm $D$ sao cho $C$ là trung điểm của $AD$, kẻ tia $Dx \\perp AD$ (khác phía với $B$ bờ $AD$) và đi đến điểm $E \\in Dx$ sao cho ba điểm $B, C, E$ thẳng hàng, đo được $DE = %s\\text{ m}$.%s'
        % (ac, goc_acb, de, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True $\\triangle ABC = \\triangle EDC$ theo trường hợp góc - cạnh - góc'
    nb_da_1_s = '$\\triangle ABC = \\triangle EDC$ theo trường hợp cạnh - góc - cạnh'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Xét $\\triangle ABC$ và $\\triangle EDC$ có $\\widehat{BAC} = \\widehat{EDC} = 90^\\circ$, $AC = DC = %s\\text{ m}$ ($C$ là trung điểm $AD$), $\\widehat{ACB} = \\widehat{ECD}$ (hai góc đối đỉnh).\\\\ '
        'Vậy $\\triangle ABC = \\triangle EDC$ (g.c.g).'
        % ac
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Số đo góc $\\widehat{CED}$ bằng $%s^\\circ$' % goc_ced
    th_da_1_s = 'Số đo góc $\\widehat{CED}$ bằng $%s^\\circ$' % goc_acb
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Trong tam giác vuông $EDC$ có $\\widehat{ECD} = \\widehat{ACB} = %s^\\circ$ (đối đỉnh) nên $\\widehat{CED} = 90^\\circ - %s^\\circ = %s^\\circ$.'
        % (goc_acb, goc_acb, goc_ced)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Khoảng cách từ bờ biển $A$ đến ngọn hải đăng $B$ bằng $%s\\text{ m}$' % de
    vd_da_1_s = 'Khoảng cách từ bờ biển $A$ đến ngọn hải đăng $B$ bằng $%s\\text{ m}$' % (2 * ac)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Từ $\\triangle ABC = \\triangle EDC$ (g.c.g) suy ra $AB = DE = %s\\text{ m}$ (hai cạnh tương ứng).' % de
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Nếu xác định điểm $E \\in Dx$ bằng cách đo góc $\\widehat{DCE} = %s^\\circ$ (cùng phía tạo thẳng hàng) thì kết quả đo $DE$ vẫn bằng $AB$' % goc_acb
    vdc_da_1_s = 'Nếu xác định điểm $E \\in Dx$ bằng cách đo góc $\\widehat{DCE} = %s^\\circ$ thì kết quả đo $DE$ sẽ sai lệch so với $AB$' % goc_acb
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Khi $\\widehat{DCE} = %s^\\circ = \\widehat{ACB}$, ba điểm $B, C, E$ thẳng hàng và $\\triangle ABC = \\triangle EDC$ vẫn thỏa mãn trường hợp góc - cạnh - góc nên $DE = AB$.'
        % goc_acb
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
