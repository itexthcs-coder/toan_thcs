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

def bt_dang16_p2_b3_c4_hh7(self):
    # Dạng 16: Ứng dụng thực tế đo khoảng cách hai điểm bị ngăn cách bởi hồ nước
    oa = random.choice([40, 45, 50, 55])
    ob = random.choice([60, 65, 70, 75])
    cd = random.choice([50, 55, 60, 65])
    ob_sai = ob + 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (O) at (0,0);'
        '\\coordinate (A) at (-2.2,1.3);'
        '\\coordinate (B) at (2.2,1.3);'
        '\\coordinate (C) at (2.2,-1.3);'
        '\\coordinate (D) at (-2.2,-1.3);'
        '\\draw[line width=1pt, dashed] (A)--(B);'
        '\\draw[line width=1pt] (A)--(C) (B)--(D) (C)--(D);'
        '\\fill (O) circle (1pt) node[right] {$O$};'
        '\\fill (A) circle (1pt) node[above left] {$A$};'
        '\\fill (B) circle (1pt) node[above right] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (D) circle (1pt) node[below left] {$D$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Để đo khoảng cách giữa hai điểm $A$ và $B$ bị ngăn cách bởi một hồ nước lớn, một nhóm kỹ sư chọn điểm $O$ trên bãi đất trống sao cho có thể nhìn thấy cả $A$ và $B$, đồng thời đo được $OA = %s\\text{ m}$, $OB = %s\\text{ m}$. Sau đó, họ đóng cọc tại điểm $C$ trên tia đối của tia $OA$ sao cho $OC = %s\\text{ m}$, và đóng cọc tại điểm $D$ trên tia đối của tia $OB$ sao cho $OD = %s\\text{ m}$. Trên bãi đất trống họ đo được $CD = %s\\text{ m}$.%s'
        % (oa, ob, oa, ob, cd, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Hai góc $\\widehat{AOB}$ và $\\widehat{COD}$ bằng nhau vì là hai góc đối đỉnh'
    nb_da_1_s = 'Hai góc $\\widehat{AOB}$ và $\\widehat{COD}$ bằng nhau vì là hai góc so le trong'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Vì $C$ nằm trên tia đối của tia $OA$ và $D$ nằm trên tia đối của tia $OB$ nên hai đường thẳng $AC$ và $BD$ cắt nhau tại $O$. Do đó $\\widehat{AOB} = \\widehat{COD}$ (hai góc đối đỉnh).'
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True $\\triangle OAB = \\triangle OCD$ theo trường hợp cạnh - góc - cạnh'
    th_da_1_s = '$\\triangle OAB = \\triangle OCD$ theo trường hợp góc - cạnh - góc'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Xét $\\triangle OAB$ và $\\triangle OCD$ có $OA = OC = %s\\text{ m}$, $\\widehat{AOB} = \\widehat{COD}$ (đối đỉnh), $OB = OD = %s\\text{ m}$.\\\\ '
        'Vậy $\\triangle OAB = \\triangle OCD$ (c.g.c).'
        % (oa, ob)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Khoảng cách thực tế giữa hai điểm $A$ và $B$ qua hồ nước bằng $%s\\text{ m}$' % cd
    vd_da_1_s = 'Khoảng cách thực tế giữa hai điểm $A$ và $B$ qua hồ nước bằng $%s\\text{ m}$' % (oa + ob)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Từ $\\triangle OAB = \\triangle OCD$ (c.g.c) suy ra $AB = CD = %s\\text{ m}$ (hai cạnh tương ứng).' % cd
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Nếu nhóm kỹ sư đo nhầm vị trí điểm $D$ khiến $OD = %s\\text{ m}$ thì khoảng cách $CD$ đo được không còn bằng $AB$' % ob_sai
    vdc_da_1_s = 'Nếu nhóm kỹ sư đo nhầm vị trí điểm $D$ khiến $OD = %s\\text{ m}$ thì khoảng cách $CD$ đo được vẫn bằng $AB$' % ob_sai
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Khi $OD = %s\\text{ m} \\neq OB$ ($%s\\text{ m}$), điều kiện hai cạnh tương ứng bằng nhau của trường hợp c.g.c bị vi phạm nên $\\triangle OAB$ và $\\triangle OCD$ không bằng nhau, dẫn đến $CD \\neq AB$.'
        % (ob_sai, ob)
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
