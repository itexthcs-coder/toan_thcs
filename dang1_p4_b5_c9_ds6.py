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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang1_p4_b5_c9_ds6(self):
    mode = random.choice(['die', 'cards'])
    if mode == 'die':
        n_trials = random.choice([7, 8, 9])
        subset = sorted(random.sample(range(1, 7), 4))
        seq = list(subset) + [random.choice(subset) for _ in range(n_trials - 4)]
        random.shuffle(seq)
        missing = [k for k in range(1, 7) if k not in subset]
        v_next = random.choice(missing)
        s_seq = '; '.join(str(x) for x in seq)
        s_sub = '; '.join(str(x) for x in subset)
        s_miss = '; '.join(str(x) for x in missing)
        full_set = '1; 2; 3; 4; 5; 6'
        obj_txt = 'gieo một con xúc xắc cân đối $6$ mặt'
        an_claim = '“Tập hợp tất cả các kết quả có thể của thí nghiệm gieo xúc xắc trên là $S = \\{%s\\}$”.' % s_sub
        binh_claim = '“Vì mặt $%d$ chưa từng xuất hiện trong $%d$ lần vừa rồi nên ở lần gieo tiếp theo chắc chắn sẽ ra mặt $%d$”.' % (v_next, n_trials, v_next)
        ev1_ok = (v_next % 2 == 0)
        ev2_ok = (v_next >= 4)
        noidungcauhoi = (
            'Trong giờ thực hành Toán, An thực hiện %s liên tiếp $%d$ lần và ghi lại dãy kết quả: $%s$. '
            'Sau đó hai bạn tranh luận như sau:\\\\\n'
            '- An nói: %s\\\\\n'
            '- Bình nói: %s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Theo em, kết luận của bạn An và của bạn Bình đúng hay sai? Giải thích.\n'
            '\\item Hãy viết tập hợp tất cả các kết quả có thể của phép thử trên. Giả sử ở lần gieo thứ $%d$ xuất hiện mặt $%d$ chấm, hãy cho biết sự kiện “Số chấm là số chẵn” và sự kiện “Số chấm không nhỏ hơn $4$” có xảy ra hay không?\n'
            '\\end{enumEX}'
        ) % (obj_txt, n_trials, s_seq, an_claim, binh_claim, n_trials + 1, v_next)
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Cả hai bạn An và Bình đều kết luận sai:\\\\\n'
            '- Bạn An sai vì tập $S$ chỉ ghi các mặt đã gặp trong $%d$ lần thử hữu hạn; vẫn còn các mặt $%s$ hoàn toàn có thể xuất hiện ở các lần gieo khác.\\\\\n'
            '- Bạn Bình sai vì mỗi lần gieo xúc xắc là ngẫu nhiên, không thể dự đoán chắc chắn mặt nào sẽ xuất hiện dựa trên các lần gieo trước đó.\n'
            '\\item Tập hợp tất cả các kết quả có thể của thí nghiệm gieo con xúc xắc là $\\{%s\\}$ (có $6$ kết quả có thể).\\\\\n'
            'Với kết quả lần gieo thứ $%d$ là mặt $%d$ chấm:\\\\\n'
            '- Sự kiện “Số chấm là số chẵn” %s (vì $%d$ là %s).\\\\\n'
            '- Sự kiện “Số chấm không nhỏ hơn $4$” %s (vì $%d %s 4$).\n'
            '\\end{enumEX}'
        ) % (
            n_trials, s_miss, full_set, n_trials + 1, v_next,
            'xảy ra' if ev1_ok else 'không xảy ra', v_next, 'số chẵn' if ev1_ok else 'số lẻ',
            'xảy ra' if ev2_ok else 'không xảy ra', v_next, '\\ge' if ev2_ok else '<'
        )
    else:
        n_trials = random.choice([7, 8])
        full_vals = sorted(random.sample(range(1, 10), 5))
        subset = sorted(random.sample(full_vals, 3))
        seq = list(subset) + [random.choice(subset) for _ in range(n_trials - 3)]
        random.shuffle(seq)
        missing = [k for k in full_vals if k not in subset]
        v_next = random.choice(missing)
        s_seq = '; '.join(str(x) for x in seq)
        s_sub = '; '.join(str(x) for x in subset)
        s_miss = '; '.join(str(x) for x in missing)
        full_set = '; '.join(str(x) for x in full_vals)
        ev1_ok = (v_next % 2 == 1)
        ev2_ok = (v_next > full_vals[2])
        noidungcauhoi = (
            'Một hộp kín chứa $5$ tấm thẻ giống nhau ghi các số $%s$. An rút ngẫu nhiên $1$ thẻ, ghi lại số rồi trả lại hộp; '
            'thực hiện $%d$ lần được dãy kết quả: $%s$. Hai bạn An và Bình nhận xét:\\\\\n'
            '- An nói: “Tập hợp tất cả các kết quả có thể của thí nghiệm trên là $S = \\{%s\\}$”.\\\\\n'
            '- Bình nói: “Vì số $%d$ chưa ra lần nào nên ở lần rút tiếp theo không bao giờ rút được thẻ ghi số $%d$”.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Nhận xét của mỗi bạn đúng hay sai? Giải thích rõ.\n'
            '\\item Viết tập hợp tất cả các kết quả có thể của thí nghiệm trên. Nếu ở lần rút tiếp theo rút được thẻ ghi số $%d$, hãy cho biết sự kiện “Số trên thẻ là số lẻ” và sự kiện “Số trên thẻ lớn hơn $%d$” có xảy ra hay không?\n'
            '\\end{enumEX}'
        ) % (full_set, n_trials, s_seq, s_sub, v_next, v_next, v_next, full_vals[2])
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Cả hai nhận xét đều sai:\\\\\n'
            '- Bạn An nhầm giữa kết quả thu được trong $%d$ lần thử với toàn bộ tập kết quả có thể (bỏ sót các số $%s$ vẫn có trong hộp).\\\\\n'
            '- Bạn Bình sai vì thẻ ghi số $%d$ vẫn nằm trong hộp nên ở mỗi lần rút tiếp theo đều có thể xuất hiện.\n'
            '\\item Tập hợp tất cả các kết quả có thể là $\\{%s\\}$ (có $5$ kết quả có thể).\\\\\n'
            'Nếu rút được thẻ ghi số $%d$:\\\\\n'
            '- Sự kiện “Số trên thẻ là số lẻ” %s (vì $%d$ là %s).\\\\\n'
            '- Sự kiện “Số trên thẻ lớn hơn $%d$” %s (vì $%d %s %d$).\n'
            '\\end{enumEX}'
        ) % (
            n_trials, s_miss, v_next, full_set, v_next,
            'xảy ra' if ev1_ok else 'không xảy ra', v_next, 'số lẻ' if ev1_ok else 'số chẵn',
            full_vals[2], 'xảy ra' if ev2_ok else 'không xảy ra', v_next, '>' if ev2_ok else '\\le', full_vals[2]
        )
    return _p4_wrap(noidungcauhoi, loigiai)
